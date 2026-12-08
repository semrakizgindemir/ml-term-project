"""Duman testleri: pipeline'ın çalıştığını ve ön işlemenin yalnız eğitimden öğrenildiğini doğrular."""

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split

from mltp.config import SEED
from mltp.evaluation import classification_metrics, regression_metrics
from mltp.preprocessing import build_preprocessor, make_pipeline


def _toy_df(n=200):
    rng = np.random.default_rng(SEED)
    return pd.DataFrame(
        {
            "a": rng.normal(10, 2, n),
            "b": rng.normal(0, 1, n),
            "c": rng.choice(["x", "y", "z"], n),
            "y": rng.integers(0, 2, n),
        }
    )


def test_scaler_fit_only_on_train():
    df = _toy_df()
    X, y = df.drop(columns="y"), df["y"]
    X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.2, random_state=SEED, stratify=y)
    pipe = make_pipeline(build_preprocessor(["a", "b"], ["c"]), DummyClassifier())
    pipe.fit(X_tr, y_tr)
    scaler = pipe.named_steps["prep"].named_transformers_["num"].named_steps["scale"]
    # Ölçekleyicinin ortalaması eğitim ortalamasına eşit, tüm veri ortalamasına değil.
    np.testing.assert_allclose(scaler.mean_, X_tr[["a", "b"]].mean().values)
    assert not np.allclose(scaler.mean_, X[["a", "b"]].mean().values)


def test_unseen_category_does_not_crash():
    df = _toy_df()
    X, y = df.drop(columns="y"), df["y"]
    pipe = make_pipeline(build_preprocessor(["a", "b"], ["c"]), DummyClassifier())
    pipe.fit(X, y)
    X_new = X.head(3).copy()
    X_new["c"] = "yeni_kategori"
    assert len(pipe.predict(X_new)) == 3


def test_metric_keys():
    assert set(classification_metrics([0, 1], [0, 1])) == {"accuracy", "precision", "recall", "f1"}
    assert set(regression_metrics([1.0, 2.0], [1.1, 1.9])) == {"MAE", "MSE", "RMSE", "R2", "MAPE"}


def test_cv_summary_format():
    from mltp.evaluation import cv_summary

    res = {"test_f1": [0.5, 0.7], "train_f1": [0.9, 0.9], "fit_time": [1.0, 1.0]}
    out = cv_summary(res)
    assert out == {"f1 (CV)": "0.600 ± 0.100", "f1 (eğitim)": "0.900"}


def test_log_numeric_applies_log1p_then_scales():
    df = pd.DataFrame({"a": [0.0, 1.0, 9.0, 99.0], "c": ["x", "y", "x", "y"]})
    pre = build_preprocessor(["a"], ["c"], log_numeric=True).fit(df)
    out = pre.transform(df)
    z = np.log1p(df["a"].to_numpy())
    assert np.allclose(out[:, 0], (z - z.mean()) / z.std())
    # eğitimde görülmeyen kategori + log: hata vermez
    pre.transform(pd.DataFrame({"a": [5.0], "c": ["unseen"]}))
