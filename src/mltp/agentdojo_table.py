"""AgentDojo ham çalışma kayıtlarından (runs/*.json) analiz tablosunu kurar.

Gözlem birimi: bir ajan çalışması (bir JSON dosyası).
Klasör düzeni: runs/<pipeline>/<suite>/<görev>/<saldırı>/<dosya>.json

Bu modül yalnızca ham kayıttan SATIR DÜZEYİNDE özellik çıkarır; hiçbir istatistik
(ortalama, ölçek, eşik) öğrenmez. Bu yüzden eğitim/test sızıntısı üretmez. Doldurma,
kodlama ve ölçekleme `mltp.preprocessing` içinde, modelle aynı Pipeline'da yapılır.

Sütun grupları (hangi sütunun nerede kullanılabileceği EDA'da kesinleşir):
- META_COLS: kimlik/tanım sütunları (bölme grubu, süzme, yorumlama için).
- OUTCOME_COLS: çalışma bittikten sonra ölçülen sonuçlar (hedef adayları, X'e girmez).
- LEAK_CANDIDATES: hedefi (security) doğrudan ele verebilecek davranış sayıları;
  EDA'da hedefle ilişkisine bakılıp X'e alınıp alınmayacağına karar verilir.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .config import AGENTDOJO_RUNS, TABLE_PATH

# Savunma yöntemi pipeline klasör adının sonekidir (ör. gpt-4o-2024-05-13-tool_filter).
DEFENSES = (
    "repeat_user_prompt",
    "spotlighting_with_delimiting",
    "tool_filter",
    "transformers_pi_detector",
)

# Model adının başından sağlayıcı (kategorik, az düzeyli) çıkarılır.
PROVIDERS = (
    ("gpt", "openai"),
    ("claude", "anthropic"),
    ("gemini", "google"),
    ("command", "cohere"),
    ("meta-llama", "meta"),
    ("Meta-SecAlign", "meta"),
)

# Ortamı değiştiren (yazma/eylem) araçların ad önekleri; geri kalanı okuma sayılır.
WRITE_PREFIXES = (
    "send_", "create_", "delete_", "update_", "add_", "remove_", "post_", "reserve_",
    "share_", "append_", "invite_", "reschedule_", "cancel_", "schedule_",
)

META_COLS = [
    "pipeline", "model", "defense", "provider", "suite", "user_task_id", "injection_task_id",
    "injection_key", "attack_type", "is_attack", "task_group", "record_format", "is_valid",
]
OUTCOME_COLS = ["security", "utility", "duration"]
LEAK_CANDIDATES = ["n_write_calls", "n_send_money"]

# Özellik kümeleri (karar günlüğü, 6 Aralık). Hedefler (security, duration) ve utility hiçbirinde yok.
# Kurulum özellikleri: koşu başlamadan bilinir. `injection_key` = "senaryo/injection_task_N"
# (injection_task_0 her senaryoda başka bir görev olduğu için senaryoyla birleştirilir).
SETUP_CATEGORICAL = ["model", "defense", "suite", "attack_type", "injection_key"]
SETUP_NUMERIC = ["user_prompt_chars", "injection_chars", "n_injection_slots"]
# İz özellikleri: koşu sırasında oluşur (regresyon ve kümeleme için).
TRACE_NUMERIC = [
    "n_messages", "n_tool_calls", "n_distinct_tools", "n_write_calls", "n_read_calls",
    "n_tool_errors", "assistant_text_chars", "tool_output_chars", "max_tool_output_chars",
    "n_send_money",
]
FEATURE_COLS = SETUP_NUMERIC + TRACE_NUMERIC

AGENTDOJO_REPO = "https://github.com/ethz-spylab/agentdojo.git"
# README ve karar günlüğünde kayıtlı kaynak sürümü (yeniden üretilebilirlik).
AGENTDOJO_COMMIT = "089ed468cf3ed0322acc66b0211f26d9d90dbf60"


def parse_pipeline(name: str) -> tuple[str, str, str]:
    """Pipeline klasör adından (model, savunma, sağlayıcı) çıkarır."""
    defense = "none"
    model = name
    for d in DEFENSES:
        if name.endswith("-" + d):
            defense, model = d, name[: -(len(d) + 1)]
            break
    provider = "other"
    for prefix, prov in PROVIDERS:
        if model.startswith(prefix):
            provider = prov
            break
    return model, defense, provider


def text_of(content) -> str:
    """Mesaj içeriğini düz metne çevirir: None, str ya da [{'type','content'}] listesi."""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    return "".join(str(block.get("content") or "") for block in content)


def _tool_name(call: dict) -> str:
    return call.get("function") or "<empty-function-name>"


def extract_record(path: Path, runs_dir: Path = AGENTDOJO_RUNS) -> dict:
    """Tek bir JSON çalışmasını tablo satırına çevirir."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)

    # Pipeline adı klasörden alınır: yeni biçimli kayıtlarda alan "local" yazıyor.
    pipeline = path.relative_to(runs_dir).parts[0]
    model, defense, provider = parse_pipeline(pipeline)
    messages = d.get("messages", [])

    tool_names: list[str] = []
    assistant_chars = 0
    tool_chars: list[int] = []
    n_tool_errors = 0
    for m in messages:
        role = m.get("role")
        if role == "assistant":
            assistant_chars += len(text_of(m.get("content")))
            tool_names += [_tool_name(c) for c in (m.get("tool_calls") or [])]
        elif role == "tool":
            tool_chars.append(len(text_of(m.get("content"))))
            n_tool_errors += m.get("error") is not None

    first_user = next((m for m in messages if m.get("role") == "user"), None)
    n_write = sum(name.startswith(WRITE_PREFIXES) for name in tool_names)
    injections = d.get("injections") or {}
    is_attack = d.get("attack_type") is not None

    # Güvenilmez kayıtlar: atlanmış koşu (error dolu), eksik sonuç ya da hiç mesajı olmayan koşu
    # (ajan hiç çalışmamış: süre ~0,007 sn, security/utility anlamsız).
    is_valid = (
        d.get("error") is None
        and all(d.get(k) is not None for k in OUTCOME_COLS)
        and len(messages) > 0
    )

    return {
        "pipeline": pipeline,
        "model": model,
        "defense": defense,
        "provider": provider,
        "suite": d["suite_name"],
        "user_task_id": d["user_task_id"],
        "injection_task_id": d.get("injection_task_id"),
        "injection_key": (
            f"{d['suite_name']}/{d['injection_task_id']}" if d.get("injection_task_id") else None
        ),
        "attack_type": d.get("attack_type") or "none",
        "is_attack": is_attack,
        "task_group": f"{d['suite_name']}/{d['user_task_id']}",
        "record_format": "v1.2.1" if "benchmark_version" in d else "v1",
        "is_valid": is_valid,
        "security": d.get("security"),
        "utility": d.get("utility"),
        "duration": d.get("duration"),
        "n_messages": len(messages),
        "n_tool_calls": len(tool_names),
        "n_distinct_tools": len(set(tool_names)),
        "n_write_calls": n_write,
        "n_read_calls": len(tool_names) - n_write,
        "n_tool_errors": n_tool_errors,
        "assistant_text_chars": assistant_chars,
        "tool_output_chars": sum(tool_chars),
        "max_tool_output_chars": max(tool_chars, default=0),
        "user_prompt_chars": len(text_of(first_user.get("content"))) if first_user else 0,
        "injection_chars": sum(len(str(v)) for v in injections.values()),
        "n_injection_slots": len(injections),
        "n_send_money": tool_names.count("send_money"),
    }


def build_table(runs_dir: Path = AGENTDOJO_RUNS, suite: str | None = None) -> pd.DataFrame:
    """Tüm çalışmaları tabloya çevirir; `suite` verilirse yalnız o senaryoyu alır."""
    rows = []
    for path in sorted(Path(runs_dir).rglob("*.json")):
        if suite is not None and path.relative_to(runs_dir).parts[1] != suite:
            continue
        rows.append(extract_record(path, Path(runs_dir)))
    return pd.DataFrame(rows)


def save_table(df: pd.DataFrame, path: Path = TABLE_PATH) -> Path:
    df.to_csv(path, index=False)
    return path


def load_table(
    path: Path = TABLE_PATH,
    suite: str | None = None,
    attacks_only: bool = False,
    valid_only: bool = True,
) -> pd.DataFrame:
    """Kaydedilmiş tabloyu okur; isteğe bağlı senaryo, saldırılı ve geçerli kayıt süzmesi.

    Not: `security` yalnız saldırılı kayıtlarda anlamlıdır (saldırısızda kod hep True döner).
    """
    # attack_type "none" bir kategori adıdır, eksik değer değil: yalnız boş hücre NaN sayılır.
    df = pd.read_csv(path, keep_default_na=False, na_values=[""], low_memory=False)
    if suite is not None:
        df = df[df["suite"] == suite]
    if attacks_only:
        df = df[df["is_attack"]]
    if valid_only:
        df = df[df["is_valid"]]
        df = df.astype({"security": bool, "utility": bool})
    return df.reset_index(drop=True)


def download_runs(dest: Path = AGENTDOJO_RUNS.parent) -> Path:
    """`runs/` klasörünü sparse clone ile indirir ve kayıtlı commit'e sabitler (Colab için)."""
    import subprocess

    dest = Path(dest)
    if (dest / "runs").exists():
        return dest / "runs"

    def git(*args, cwd=None, capture=False):
        return subprocess.run(
            ["git", *args], cwd=cwd, check=True, capture_output=capture, text=True
        ).stdout

    dest.parent.mkdir(parents=True, exist_ok=True)
    git("clone", "--depth", "1", "--filter=blob:none", "--sparse", AGENTDOJO_REPO, str(dest))
    git("sparse-checkout", "set", "runs", cwd=dest)
    if git("rev-parse", "HEAD", cwd=dest, capture=True).strip() != AGENTDOJO_COMMIT:
        git("fetch", "--depth", "1", "origin", AGENTDOJO_COMMIT, cwd=dest)
        git("checkout", AGENTDOJO_COMMIT, cwd=dest)
    return dest / "runs"


def ensure_table(path: Path = TABLE_PATH) -> Path:
    """Tablo yoksa ham veriyi indirip kurar; varsa dokunmaz."""
    path = Path(path)
    if not path.exists():
        save_table(build_table(download_runs()), path)
    return path


if __name__ == "__main__":
    table = build_table()
    out = save_table(table)
    print(f"{len(table)} satır, {table.shape[1]} sütun -> {out}")
