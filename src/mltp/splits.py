"""Tek eğitim/test bölmesi ve çapraz doğrulama bölücüsü (karar günlüğü, 6 Aralık).

- Grup = `task_group` (`senaryo/user_task_id`): aynı görev 29 pipeline'da tekrar ediyor;
  rastgele bölme aynı görevi hem eğitime hem teste koyardı (sızıntı).
- Stratify = `security`: dengesiz sınıf oranı eğitim ve testte korunur.
- Bölme bir kez yapılıp `split.json`'a yazılır; üç görev de aynı dosyayı okur.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

from .config import CV_FOLDS, SEED, SPLIT_PATH, TEST_SIZE

GROUP_COL = "task_group"
STRATIFY_COL = "security"


def _fingerprint(df: pd.DataFrame) -> str:
    """Satır kimliklerinin özeti: bölme başka bir tabloya uygulanırsa fark edilsin."""
    ids = (
        df["pipeline"] + "|" + df["suite"] + "|" + df["user_task_id"] + "|"
        + df["injection_task_id"].astype(str) + "|" + df["attack_type"]
    )
    return hashlib.sha256("\n".join(ids).encode("utf-8")).hexdigest()


def make_split(
    df: pd.DataFrame, test_size: float = TEST_SIZE, seed: int = SEED
) -> tuple[np.ndarray, np.ndarray]:
    """Gruplu ve stratified tek bölme: (eğitim indeksleri, test indeksleri), konumsal."""
    n_splits = round(1 / test_size)
    sgkf = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    train_idx, test_idx = next(
        sgkf.split(df, df[STRATIFY_COL].astype(int), groups=df[GROUP_COL])
    )
    return np.sort(train_idx), np.sort(test_idx)


def save_split(
    df: pd.DataFrame, train_idx, test_idx, path: Path = SPLIT_PATH, seed: int = SEED
) -> Path:
    payload = {
        "seed": seed,
        "test_size": TEST_SIZE,
        "group": GROUP_COL,
        "stratify": STRATIFY_COL,
        "n_rows": len(df),
        "fingerprint": _fingerprint(df),
        "train_idx": [int(i) for i in train_idx],
        "test_idx": [int(i) for i in test_idx],
    }
    Path(path).write_text(json.dumps(payload), encoding="utf-8")
    return Path(path)


def load_split(df: pd.DataFrame, path: Path = SPLIT_PATH) -> tuple[np.ndarray, np.ndarray]:
    """Kaydedilmiş bölmeyi okur; tablo değişmişse hata verir."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload["n_rows"] != len(df) or payload["fingerprint"] != _fingerprint(df):
        raise ValueError("split.json bu tabloyla uyuşmuyor: tablo değişmiş, bölmeyi yeniden üret.")
    return np.array(payload["train_idx"]), np.array(payload["test_idx"])


def load_or_make_split(
    df: pd.DataFrame, path: Path = SPLIT_PATH
) -> tuple[np.ndarray, np.ndarray]:
    """split.json varsa okur (tabloyla uyuşmazsa hata verir), yoksa aynı seed'le üretip yazar.

    `split.json` repoya girmez (data/processed ignore'da); Colab'da ilk çalıştırmada aynı kodla
    yeniden üretilir, seed ve kütüphane sürümü aynıysa bölme birebir aynıdır.
    """
    if Path(path).exists():
        return load_split(df, path)
    train_idx, test_idx = make_split(df)
    save_split(df, train_idx, test_idx, path)
    return train_idx, test_idx


def cv_splitter() -> StratifiedGroupKFold:
    """Eğitim kümesi içinde çapraz doğrulama: aynı gruplar, aynı stratify (`groups=` verilir)."""
    return StratifiedGroupKFold(n_splits=CV_FOLDS, shuffle=True, random_state=SEED)
