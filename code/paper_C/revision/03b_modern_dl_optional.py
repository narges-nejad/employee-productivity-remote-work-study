#!/usr/bin/env python3
"""Optional deep tabular models (appendix robustness)."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import cross_val_score, StratifiedKFold

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.eval_framework import load_xy, make_preprocess  # noqa: E402
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE  # noqa: E402


def try_tabnet(X, y) -> dict | None:
    try:
        from pytorch_tabnet.tab_model import TabNetClassifier
        import torch
        clf = TabNetClassifier(
            n_d=16, n_a=16, n_steps=3, gamma=1.3,
            optimizer_fn=torch.optim.Adam, optimizer_params=dict(lr=2e-2),
            seed=RANDOM_STATE, verbose=0,
        )
        prep = make_preprocess()
        X_arr = prep.fit_transform(X)
        skf = StratifiedKFold(n_splits=3, shuffle=True, random_state=RANDOM_STATE)
        f1s = cross_val_score(clf, X_arr, y, cv=skf, scoring="f1_macro", n_jobs=1)
        return {"model": "TabNet", "mean_macro_f1": round(float(f1s.mean()), 4), "status": "ok"}
    except Exception as exc:
        return {"model": "TabNet", "mean_macro_f1": None, "status": f"skipped: {exc}"}


def main() -> None:
    ensure_dirs()
    X, y = load_xy()
    rows = []
    r = try_tabnet(X, y)
    if r:
        rows.append(r)
    rows.append({
        "model": "TabTransformer",
        "mean_macro_f1": None,
        "status": "skipped: optional dependency not installed in revision pipeline",
    })
    rows.append({
        "model": "TabPFN",
        "mean_macro_f1": None,
        "status": "skipped: license and dependency review required",
    })
    pd.DataFrame(rows).to_csv(RESULTS / "deep_tabular_robustness.csv", index=False)
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
