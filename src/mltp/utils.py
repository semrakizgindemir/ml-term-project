"""Yeniden üretilebilirlik ve çıktı kaydetme yardımcıları."""

import json
import os
import random

import numpy as np

from .config import FIGURES, RESULTS, SEED


def set_seed(seed: int = SEED) -> None:
    """Python, NumPy ve hash seed'ini sabitler."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)


def save_fig(fig, name: str, dpi: int = 150) -> None:
    """Grafiği reports/figures/ altına PNG olarak kaydeder."""
    fig.savefig(FIGURES / f"{name}.png", dpi=dpi, bbox_inches="tight")


def save_json(obj, name: str) -> None:
    """Sonuç sözlüğünü results/ altına JSON olarak kaydeder."""
    with open(RESULTS / f"{name}.json", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, default=float)
