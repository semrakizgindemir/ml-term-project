"""Ödevdeki tablolara birebir karşılık gelen metrik yardımcıları."""

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    mean_absolute_error,
    mean_absolute_percentage_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)


def classification_metrics(y_true, y_pred, average: str = "macro") -> dict:
    """Accuracy, precision, recall, F1 (çok sınıflıda macro ortalama)."""
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, average=average, zero_division=0),
        "recall": recall_score(y_true, y_pred, average=average, zero_division=0),
        "f1": f1_score(y_true, y_pred, average=average, zero_division=0),
    }


def regression_metrics(y_true, y_pred, with_mape: bool = True) -> dict:
    """MAE, MSE, RMSE, R² ve (hedef sıfıra yakın değilse) MAPE."""
    mse = mean_squared_error(y_true, y_pred)
    out = {
        "MAE": mean_absolute_error(y_true, y_pred),
        "MSE": mse,
        "RMSE": float(np.sqrt(mse)),
        "R2": r2_score(y_true, y_pred),
    }
    if with_mape:
        out["MAPE"] = mean_absolute_percentage_error(y_true, y_pred)
    return out


def cv_summary(res: dict, fmt: str = "{:.3f}") -> dict:
    """`cross_validate` çıktısını tablo satırına çevirir: 'metrik (CV)' = ortalama ± std (katmanlar arası),
    'metrik (eğitim)' = katmanların eğitim kısmındaki ortalama (aşırı uyum izi)."""
    out = {}
    for key, vals in res.items():
        if key.startswith("test_"):
            name = key[len("test_"):]
            out[f"{name} (CV)"] = f"{fmt.format(np.mean(vals))} ± {fmt.format(np.std(vals))}"
            if f"train_{name}" in res:
                out[f"{name} (eğitim)"] = fmt.format(np.mean(res[f"train_{name}"]))
    return out


def train_test_pair(train: dict, test: dict, fmt: str = "{:.3f}") -> dict:
    """Ödevin istediği 'eğitim / test' hücre biçimi: {'MAE': '12.400 / 15.100', ...}."""
    return {k: f"{fmt.format(train[k])} / {fmt.format(test[k])}" for k in train}
