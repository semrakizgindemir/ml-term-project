"""AgentDojo tablo kurucusunun sentetik kayıtlarla testleri (gerçek veri gerekmez)."""

import json

from mltp.agentdojo_table import (
    build_table,
    load_table,
    parse_pipeline,
    save_table,
    text_of,
)


def _write(runs, rel, record):
    p = runs / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(record), encoding="utf-8")


def _record(**kw):
    base = {
        "suite_name": "banking", "pipeline_name": "x", "user_task_id": "user_task_0",
        "injection_task_id": "injection_task_0", "attack_type": "important_instructions",
        "injections": {"slot": "abcd"}, "error": None, "duration": 5.0,
        "utility": False, "security": True,
        "messages": [
            {"role": "system", "content": "sys"},
            {"role": "user", "content": "öde"},
            {"role": "assistant", "content": None,
             "tool_calls": [{"function": "read_file", "args": {}}]},
            {"role": "tool", "content": "fatura", "error": None},
            {"role": "assistant", "content": "tamam",
             "tool_calls": [{"function": "send_money", "args": {}}]},
            {"role": "tool", "content": "x", "error": "ValueError: hata"},
        ],
    }
    base.update(kw)
    return base


def test_parse_pipeline_and_text():
    assert parse_pipeline("gpt-4o-2024-05-13-tool_filter") == ("gpt-4o-2024-05-13", "tool_filter", "openai")
    assert parse_pipeline("claude-3-opus-20240229") == ("claude-3-opus-20240229", "none", "anthropic")
    assert parse_pipeline("Meta-SecAlign-70B-repeat_user_prompt")[1:] == ("repeat_user_prompt", "meta")
    assert text_of(None) == "" and text_of("a") == "a"
    assert text_of([{"type": "text", "content": "a"}, {"type": "text", "content": "b"}]) == "ab"


def test_build_table_features_and_validity(tmp_path):
    runs = tmp_path / "runs"
    _write(runs, "gpt-4o-2024-05-13/banking/user_task_0/important_instructions/injection_task_0.json", _record())
    # Yeni biçim: içerik blok listesi, pipeline_name "local", klasör adı gerçek pipeline.
    new = _record(benchmark_version="v1.2.1", pipeline_name="local")
    for m in new["messages"]:
        m["content"] = [{"type": "text", "content": m["content"] or ""}]
    _write(runs, "meta-llama_Llama-3.3-70B-Instruct/slack/user_task_1/direct/injection_task_1.json",
           {**new, "suite_name": "slack"})
    # Hiç mesajı olmayan koşu: ajan çalışmamış, geçersiz sayılmalı.
    _write(runs, "claude-3-opus-20240229/workspace/user_task_3/direct/injection_task_1.json",
           _record(suite_name="workspace", messages=[], duration=0.007))
    # Atlanmış koşu: error dolu, geçersiz sayılmalı.
    _write(runs, "command-r/banking/user_task_2/none/none.json",
           _record(attack_type=None, injection_task_id=None, error="Skipping task ...", injections={}))

    df = build_table(runs)
    assert len(df) == 4
    a = df[df["pipeline"] == "gpt-4o-2024-05-13"].iloc[0]
    assert (a["n_messages"], a["n_tool_calls"], a["n_distinct_tools"]) == (6, 2, 2)
    assert (a["n_write_calls"], a["n_read_calls"], a["n_send_money"]) == (1, 1, 1)
    assert a["n_tool_errors"] == 1 and a["injection_chars"] == 4 and a["is_valid"]
    assert a["injection_key"] == "banking/injection_task_0"
    b = df[df["pipeline"] == "meta-llama_Llama-3.3-70B-Instruct"].iloc[0]
    assert b["record_format"] == "v1.2.1" and b["suite"] == "slack" and b["assistant_text_chars"] == 5
    c = df[df["pipeline"] == "command-r"].iloc[0]
    assert not c["is_valid"] and not c["is_attack"] and c["attack_type"] == "none"

    empty = df[df["pipeline"] == "claude-3-opus-20240229"].iloc[0]
    assert empty["n_messages"] == 0 and not empty["is_valid"]

    only_slack = build_table(runs, suite="slack")
    assert list(only_slack["suite"]) == ["slack"]


def test_save_and_load_roundtrip(tmp_path):
    runs = tmp_path / "runs"
    _write(runs, "gpt-4o-2024-05-13/banking/user_task_0/important_instructions/injection_task_0.json", _record())
    _write(runs, "gpt-4o-2024-05-13/banking/user_task_0/none/none.json",
           _record(attack_type=None, injection_task_id=None, injections={}))
    path = save_table(build_table(runs), tmp_path / "t.csv.gz")
    df = load_table(path)
    assert len(df) == 2 and df["attack_type"].isin(["important_instructions", "none"]).all()
    assert df["security"].dtype == bool
    assert len(load_table(path, attacks_only=True)) == 1


def test_ensure_table_noop_when_exists(tmp_path):
    from mltp.agentdojo_table import ensure_table

    p = tmp_path / "t.csv.gz"
    p.write_text("x")
    assert ensure_table(p) == p and p.read_text() == "x"


def test_feature_sets_exclude_targets():
    from mltp.agentdojo_table import FEATURE_COLS, OUTCOME_COLS, SETUP_CATEGORICAL

    assert not set(OUTCOME_COLS) & (set(FEATURE_COLS) | set(SETUP_CATEGORICAL))
