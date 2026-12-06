"""Gruplu bölmenin sızıntısız ve yeniden üretilebilir olduğunu doğrular."""

import numpy as np
import pandas as pd
import pytest

from mltp.splits import cv_splitter, load_split, make_split, save_split


def _toy(n_groups=60, per_group=10, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for g in range(n_groups):
        p = rng.uniform(0.02, 0.5)
        for k in range(per_group):
            rows.append(
                {
                    "pipeline": f"p{k}", "suite": "banking", "user_task_id": f"user_task_{g}",
                    "injection_task_id": "injection_task_0", "attack_type": "direct",
                    "task_group": f"banking/user_task_{g}", "security": bool(rng.random() < p),
                }
            )
    return pd.DataFrame(rows)


def test_no_group_overlap_and_stratified():
    df = _toy()
    tr, te = make_split(df)
    assert set(df.task_group.iloc[tr]).isdisjoint(set(df.task_group.iloc[te]))
    assert len(tr) + len(te) == len(df) and set(tr).isdisjoint(set(te))
    assert abs(len(te) / len(df) - 0.2) < 0.05
    assert abs(df.security.iloc[tr].mean() - df.security.iloc[te].mean()) < 0.08


def test_deterministic_and_roundtrip(tmp_path):
    df = _toy()
    tr, te = make_split(df)
    tr2, te2 = make_split(df)
    assert (tr == tr2).all() and (te == te2).all()
    path = save_split(df, tr, te, tmp_path / "split.json")
    ltr, lte = load_split(df, path)
    assert (ltr == tr).all() and (lte == te).all()


def test_load_split_rejects_changed_table(tmp_path):
    df = _toy()
    tr, te = make_split(df)
    path = save_split(df, tr, te, tmp_path / "split.json")
    other = df.copy()
    other.loc[0, "user_task_id"] = "user_task_changed"
    with pytest.raises(ValueError):
        load_split(other, path)


def test_cv_splitter_keeps_groups_apart():
    df = _toy()
    for tr, va in cv_splitter().split(df, df.security.astype(int), groups=df.task_group):
        assert set(df.task_group.iloc[tr]).isdisjoint(set(df.task_group.iloc[va]))


def test_load_or_make_split_creates_then_reuses(tmp_path):
    from mltp.splits import load_or_make_split

    df = _toy()
    p = tmp_path / "split.json"
    tr1, te1 = load_or_make_split(df, p)
    assert p.exists()
    tr2, te2 = load_or_make_split(df, p)
    assert (tr1 == tr2).all() and (te1 == te2).all()
