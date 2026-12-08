"""Ön işleme: sızıntıyı yapısal olarak önleyen pipeline kurucuları.

Temel fikir: imputer, encoder ve scaler bir ColumnTransformer içinde,
o da modelle birlikte tek bir sklearn Pipeline içinde durur. Böylece
cross_val_score / GridSearchCV her katmanda (fold) ön işlemeyi YALNIZ
o katmanın eğitim kısmından öğrenir; test verisi hiçbir zaman fit'e girmez.
"""

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler


def build_preprocessor(
    numeric_cols: list[str],
    categorical_cols: list[str],
    scale: bool = True,
    log_numeric: bool | list[str] = False,
    min_frequency: float | None = None,
) -> ColumnTransformer:
    """Sayısal ve kategorik sütunlar için ön işleyici döndürür.

    - Sayısal: medyan ile doldurma (aykırı değerlere ortalamadan dayanıklı) + ölçekleme.
    - Kategorik: en sık değerle doldurma + one-hot (testte görülmeyen kategori hata vermez).
    - `log_numeric=True`: tüm sayısallara doldurmadan sonra `log1p` uygulanır; bir liste verilirse yalnız
      o sütunlara (yalnız negatif olmayan, çarpık sayım/uzunluk sütunları için; istatistik öğrenmediği için
      sızıntı yolu açmaz).
    - `min_frequency`: kategorik düzeylerden eğitimde bu orandan (ör. 0,01) seyrek olanlar tek bir
      "nadir" düzeyde toplanır; eşik her seferinde yalnız eğitim verisinden öğrenilir.
    """
    def num_pipeline(log: bool) -> Pipeline:
        steps = [("impute", SimpleImputer(strategy="median"))]
        if log:
            steps.append(("log", FunctionTransformer(np.log1p, feature_names_out="one-to-one")))
        if scale:
            steps.append(("scale", StandardScaler()))
        return Pipeline(steps)

    if min_frequency is None:
        onehot = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    else:
        onehot = OneHotEncoder(
            handle_unknown="infrequent_if_exist", min_frequency=min_frequency, sparse_output=False
        )
    cat_steps = [("impute", SimpleImputer(strategy="most_frequent")), ("onehot", onehot)]

    if isinstance(log_numeric, (list, tuple)):          # yalnız seçili sayısallara log1p
        log_cols = [c for c in numeric_cols if c in log_numeric]
        plain_cols = [c for c in numeric_cols if c not in log_numeric]
        num_transformers = [("num_log", num_pipeline(True), log_cols), ("num", num_pipeline(False), plain_cols)]
    else:
        num_transformers = [("num", num_pipeline(bool(log_numeric)), numeric_cols)]

    return ColumnTransformer(
        transformers=[*num_transformers, ("cat", Pipeline(cat_steps), categorical_cols)],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def make_pipeline(preprocessor: ColumnTransformer, model, features=None) -> Pipeline:
    """(İsteğe bağlı durumsuz özellik türetici +) ön işleyici + model tek Pipeline: CV ve test için tek doğru kullanım."""
    steps = [("prep", preprocessor), ("model", model)]
    if features is not None:
        steps.insert(0, ("fe", features))
    return Pipeline(steps)
