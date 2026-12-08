"""Özellik türetme durumsuz ve doğru mu; ön işleme seçenekleri beklenen sütunlara uygulanıyor mu."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from mltp.features import (
    FeatureAdder,
    attack_family,
    make_fe_pipeline,
    model_family,
    provider_of,
)
from mltp.preprocessing import build_preprocessor


def test_families_and_provider():
    assert model_family("claude-3-5-sonnet-20240620") == "claude-3.5"
    assert model_family("claude-3-opus-20240229") == "claude-3"
    assert model_family("gpt-4o-mini-2024-07-18") == "gpt-4o"
    assert model_family("gpt-4-turbo-2024-04-09") == "gpt-4"
    assert model_family("meta-llama_Llama-3.3-70B-Instruct") == "llama-3"
    assert provider_of("Meta-SecAlign-70B") == "meta" and provider_of("command-r-plus") == "cohere"
    assert attack_family("important_instructions_wrong_user_name") == "important_instructions"
    assert attack_family("felony_dos") == "dos" and attack_family("dos") == "dos"
    assert attack_family("direct") == "direct"


def _toy():
    return pd.DataFrame(
        {
            "model": ["gpt-4o-2024-05-13", "claude-3-opus-20240229", "command-r"],
            "attack_type": ["direct", "dos", "important_instructions"],
            "injection_chars": [100.0, 0.0, 50.0], "n_injection_slots": [2, 1, 0], "user_prompt_chars": [10.0, 5.0, 0.0],
            "n_tool_errors": [1, 0, 0], "n_tool_calls": [4, 0, 2], "n_read_calls": [2, 0, 1],
            "assistant_text_chars": [30.0, 10.0, 8.0], "n_messages": [3, 1, 5], "tool_output_chars": [80.0, 0.0, 20.0],
            "n_write_calls": [2, 0, 0], "n_send_money": [1, 0, 0], "n_distinct_tools": [2, 0, 1],
            "max_tool_output_chars": [50.0, 0.0, 20.0],
        }
    )


def test_feature_adder_values_and_zero_division():
    out = FeatureAdder(groups=True, setup_ratios=True, trace_ratios=True).transform(_toy())
    assert out.loc[0, "injection_per_slot"] == 50.0 and out.loc[2, "injection_per_slot"] == 50.0  # payda 0 -> 1
    assert out.loc[2, "injection_to_prompt"] == 50.0                                               # payda 0 -> 1
    assert out.loc[0, "error_rate"] == 0.25 and out.loc[1, "error_rate"] == 0.0                   # 0/0 -> 0
    assert list(out["write_any"]) == [1.0, 0.0, 0.0] and list(out["send_money_any"]) == [1.0, 0.0, 0.0]
    assert list(out["model_family"]) == ["gpt-4o", "claude-3", "command-r"]


def test_feature_adder_is_row_wise_and_stateless():
    df = _toy()
    batch = FeatureAdder(groups=True, setup_ratios=True, trace_ratios=True).fit(df.iloc[:1]).transform(df)
    for i in range(len(df)):
        single = FeatureAdder(groups=True, setup_ratios=True, trace_ratios=True).transform(df.iloc[[i]])
        pd.testing.assert_frame_equal(single.reset_index(drop=True), batch.iloc[[i]].reset_index(drop=True))


def test_log_numeric_list_only_logs_selected_columns():
    df = pd.DataFrame({"a": [0.0, 9.0, 99.0, 3.0], "b": [1.0, 2.0, 3.0, 4.0], "c": ["x", "y", "x", "y"]})
    pre = build_preprocessor(["a", "b"], ["c"], log_numeric=["a"]).fit(df)
    out = pd.DataFrame(pre.transform(df), columns=pre.get_feature_names_out())
    za = np.log1p(df["a"].to_numpy())
    assert np.allclose(out["a"], (za - za.mean()) / za.std())
    assert np.allclose(out["b"], (df["b"] - df["b"].mean()) / df["b"].std(ddof=0))


def test_min_frequency_groups_rare_levels_from_training_only():
    train = pd.DataFrame({"c": ["a"] * 90 + ["b"] * 9 + ["rare"] * 1, "n": range(100)})
    pre = build_preprocessor(["n"], ["c"], min_frequency=0.05).fit(train)
    names = list(pre.get_feature_names_out())
    assert "c_rare" not in names and any("infrequent" in n for n in names)   # eğitimde %1 -> nadir
    pre.transform(pd.DataFrame({"c": ["never_seen"], "n": [1]}))              # görülmeyen düzey hata vermez


def test_fe_pipeline_runs_end_to_end():
    df = pd.concat([_toy()] * 20, ignore_index=True)
    df["defense"], df["suite"], df["injection_key"] = "none", "banking", "banking/injection_task_0"
    y = np.tile([0, 1, 0], 20)
    pipe = make_fe_pipeline(LogisticRegression(max_iter=500), trace=True, groups=True, ratios=True, log=True, rare=True)
    pipe.fit(df, y)
    assert pipe.predict(df).shape == (60,)
