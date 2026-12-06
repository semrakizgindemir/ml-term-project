"""Ön işleme: sızıntıyı yapısal olarak önleyen pipeline kurucuları.

Temel fikir: imputer, encoder ve scaler bir ColumnTransformer içinde,
o da modelle birlikte tek bir sklearn Pipeline içinde durur. Böylece
cross_val_score / GridSearchCV her katmanda (fold) ön işlemeyi YALNIZ
o katmanın eğitim kısmından öğrenir; test verisi hiçbir zaman fit'e girmez.
"""

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_preprocessor(
    numeric_cols: list[str],
    categorical_cols: list[str],
    scale: bool = True,
) -> ColumnTransformer:
    """Sayısal ve kategorik sütunlar için ön işleyici döndürür.

    - Sayısal: medyan ile doldurma (aykırı değerlere ortalamadan dayanıklı) + ölçekleme.
    - Kategorik: en sık değerle doldurma + one-hot (testte görülmeyen kategori hata vermez).
    """
    num_steps = [("impute", SimpleImputer(strategy="median"))]
    if scale:
        num_steps.append(("scale", StandardScaler()))

    cat_steps = [
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ]

    return ColumnTransformer(
        transformers=[
            ("num", Pipeline(num_steps), numeric_cols),
            ("cat", Pipeline(cat_steps), categorical_cols),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def make_pipeline(preprocessor: ColumnTransformer, model) -> Pipeline:
    """Ön işleyici + model tek bir Pipeline: CV ve test için tek doğru kullanım."""
    return Pipeline([("prep", preprocessor), ("model", model)])
