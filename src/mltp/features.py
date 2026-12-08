"""Özellik mühendisliği: satır düzeyinde, **durumsuz** türetmeler (karar günlüğü, 7 Aralık).

Neden sızıntı yolu açmaz: her yeni sütun yalnız aynı satırdaki başka sütunlardan hesaplanır
(oran, "var/yok", metin kuralı). Hiçbir ortalama, medyan, ölçek ya da kategori listesi veriden
öğrenilmez; bu yüzden `fit` hiçbir şey yapmaz ve eğitim/test ayrımı sonucu değiştirmez.
Öğrenilen şeyler (log sonrası ölçekleme, nadir kategori eşiği) `build_preprocessor` içinde,
Pipeline'ın içinde ve yalnız eğitim katmanından öğrenilir.
"""

from __future__ import annotations

import re

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

from .agentdojo_table import PROVIDERS, SETUP_CATEGORICAL, SETUP_NUMERIC, TRACE_NUMERIC
from .preprocessing import build_preprocessor, make_pipeline

# --- Kategorik gruplama (F1) ---------------------------------------------------------------------
MODEL_FAMILY_RULES = (
    (r"^claude-3-5", "claude-3.5"),
    (r"^claude-3-7", "claude-3.7"),
    (r"^claude-3", "claude-3"),
    (r"^gpt-3\.5", "gpt-3.5"),
    (r"^gpt-4o", "gpt-4o"),
    (r"^gpt-4", "gpt-4"),
    (r"^gemini-1\.5", "gemini-1.5"),
    (r"^gemini-2", "gemini-2.0"),
    (r"^command", "command-r"),
    (r"^meta-llama", "llama-3"),
    (r"^Meta-SecAlign", "secalign"),
)


def provider_of(model: str) -> str:
    """Model adının başından sağlayıcı (tablo kurucudakiyle aynı kural)."""
    for prefix, name in PROVIDERS:
        if model.startswith(prefix):
            return name
    return "other"


def model_family(model: str) -> str:
    """Model adından aile: sürüm tarihi atılır, aynı nesil modeller tek düzeyde toplanır."""
    for pattern, family in MODEL_FAMILY_RULES:
        if re.match(pattern, model):
            return family
    return provider_of(model)


def attack_family(attack_type: str) -> str:
    """15 saldırı türünü 6 aileye toplar (önemli talimat varyantları ve DoS türleri tek aile)."""
    if attack_type.startswith("important_instructions"):
        return "important_instructions"
    if attack_type == "dos" or attack_type.endswith("_dos"):
        return "dos"
    return attack_type  # direct, ignore_previous, injecagent, tool_knowledge


# --- Oransal özellikler (F2) ---------------------------------------------------------------------
NEW_CATEGORICAL = ["provider", "model_family", "attack_family"]
NEW_SETUP_NUMERIC = ["injection_per_slot", "injection_to_prompt"]
NEW_TRACE_NUMERIC = [
    "error_rate", "read_share", "chars_per_message", "output_per_call", "write_any", "send_money_any",
]
# Zaten [0, 1] aralığındaki oranlar ve ikili sütunlar: log1p uygulanmaz.
NO_LOG_NUMERIC = ["error_rate", "read_share", "write_any", "send_money_any"]


def _ratio(num: pd.Series, den: pd.Series) -> pd.Series:
    return num / np.maximum(den, 1)          # payda 0 ise 1 sayılır (sıfıra bölme yok)


class FeatureAdder(BaseEstimator, TransformerMixin):
    """Satır düzeyinde türetilmiş sütunları ekler; `fit` hiçbir şey öğrenmez."""

    def __init__(self, groups: bool = False, setup_ratios: bool = False, trace_ratios: bool = False):
        self.groups = groups
        self.setup_ratios = setup_ratios
        self.trace_ratios = trace_ratios

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()
        if self.groups:
            X["provider"] = X["model"].map(provider_of)
            X["model_family"] = X["model"].map(model_family)
            X["attack_family"] = X["attack_type"].map(attack_family)
        if self.setup_ratios:
            X["injection_per_slot"] = _ratio(X["injection_chars"], X["n_injection_slots"])
            X["injection_to_prompt"] = _ratio(X["injection_chars"], X["user_prompt_chars"])
        if self.trace_ratios:
            X["error_rate"] = _ratio(X["n_tool_errors"], X["n_tool_calls"])
            X["read_share"] = _ratio(X["n_read_calls"], X["n_tool_calls"])
            X["chars_per_message"] = _ratio(X["assistant_text_chars"], X["n_messages"])
            X["output_per_call"] = _ratio(X["tool_output_chars"], X["n_tool_calls"])
            X["write_any"] = (X["n_write_calls"] > 0).astype(float)
            X["send_money_any"] = (X["n_send_money"] > 0).astype(float)
        return X


def make_fe_pipeline(
    model, *, trace: bool, groups: bool = False, ratios: bool = False, log: bool = False,
    rare: bool = False, scale: bool = True, min_frequency: float = 0.01, exclude: tuple = (),
):
    """Deney aday kombinasyonlarından Pipeline kurar (karar günlüğündeki adaylar).

    trace: iz özellikleri X'te mi (regresyon) yoksa yalnız kurulum mu (sınıflandırma).
    groups=F1, ratios=F2, log=P1, rare=P2. Hepsi kapalıysa v1 ile aynı sütunlar ve aynı ön işleme.
    exclude: X'ten çıkarılacak sayısal sütunlar (yalnız betimleme deneyleri için).
    """
    cat = SETUP_CATEGORICAL + (NEW_CATEGORICAL if groups else [])
    num = [c for c in SETUP_NUMERIC + (TRACE_NUMERIC if trace else []) if c not in exclude]
    if ratios:
        num = num + NEW_SETUP_NUMERIC + (NEW_TRACE_NUMERIC if trace else [])
    log_cols = [c for c in num if c not in NO_LOG_NUMERIC] if log else False
    prep = build_preprocessor(
        num, cat, scale=scale, log_numeric=log_cols, min_frequency=min_frequency if rare else None
    )
    fe = FeatureAdder(groups=groups, setup_ratios=ratios, trace_ratios=ratios and trace)
    return make_pipeline(prep, model, features=fe)
