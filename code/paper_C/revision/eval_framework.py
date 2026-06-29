#!/usr/bin/env python3
"""Fair model comparison framework with repeated stratified CV."""
from __future__ import annotations

import sys
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin, clone
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import RepeatedStratifiedKFold, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.utils.class_weight import compute_sample_weight

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import N_REPEATS, N_SPLITS, CV_LABEL, SAMPLER_NAMES  # noqa: E402
from paper_C.revision.paths import FEATURE_RENAME, FEATURES, RESULTS  # noqa: E402
from shared.productivity_utils import RANDOM_STATE, build_2021_dataset, resolve_2021_csv  # noqa: E402

CATEGORICAL_COLS = ["industry_3cat", "occupation_3cat"]

# Static metadata for balancing audit (supports_class_weight, notes)
MODEL_REGISTRY: dict[str, dict] = {
    "Majority Class": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "baseline"},
    "Stratified Random": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "baseline"},
    "Multinomial Logit": {"supports_class_weight": True, "legacy_class_weight": False, "notes": ""},
    "Elastic Net Logit": {"supports_class_weight": True, "legacy_class_weight": False, "notes": ""},
    "SVM (RBF)": {"supports_class_weight": True, "legacy_class_weight": True, "notes": "legacy paper uses balanced"},
    "Random Forest": {"supports_class_weight": True, "legacy_class_weight": True, "notes": "legacy paper uses balanced"},
    "Gradient Boosting": {"supports_class_weight": False, "legacy_class_weight": True, "notes": "uses sample_weight in legacy/class_weighted"},
    "KNN": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "no class_weight in sklearn KNN"},
    "MLP": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "no class_weight in sklearn MLP"},
    "XGBoost": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "class_weighted via sample_weight"},
    "LightGBM": {"supports_class_weight": True, "legacy_class_weight": False, "notes": ""},
    "CatBoost": {"supports_class_weight": True, "legacy_class_weight": False, "notes": "auto_class_weights when class_weighted"},
    "Balanced Random Forest": {"supports_class_weight": False, "legacy_class_weight": False, "notes": "imbalance handled internally"},
}


def _use_class_weight(balancing: str) -> bool:
    return balancing == "class_weighted"


def _use_legacy_weights(balancing: str) -> bool:
    return balancing == "legacy_paper"


def make_preprocess_steps() -> list[tuple[str, Any]]:
    return [
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]


def make_preprocess() -> Pipeline:
    return Pipeline(make_preprocess_steps())


def load_xy(feature_keys: list[str] | None = None) -> tuple[pd.DataFrame, pd.Series]:
    keys = feature_keys or FEATURES
    df = build_2021_dataset(resolve_2021_csv(ROOT))
    df.rename(columns=FEATURE_RENAME, inplace=True)
    cols = [FEATURE_RENAME[k] for k in keys]
    return df[cols], df["productivity_class"]


class StratifiedRandomBaseline(BaseEstimator, ClassifierMixin):
    def fit(self, X, y):
        self.classes_ = np.unique(y)
        rng = np.random.RandomState(RANDOM_STATE)
        probs = np.bincount(y.astype(int), minlength=len(self.classes_))
        probs = probs / probs.sum()
        self.probs_ = probs
        self.rng_ = rng
        return self

    def predict(self, X):
        n = len(X)
        return self.rng_.choice(self.classes_, size=n, p=self.probs_)

    def predict_proba(self, X):
        n = len(X)
        return np.tile(self.probs_, (n, 1))


def _ece(y_true: np.ndarray, proba: np.ndarray, n_bins: int = 10) -> float:
    conf = proba.max(axis=1)
    pred = proba.argmax(axis=1)
    bins = np.linspace(0, 1, n_bins + 1)
    ece = 0.0
    for i in range(n_bins):
        mask = (conf > bins[i]) & (conf <= bins[i + 1])
        if mask.sum() == 0:
            continue
        acc = (pred[mask] == y_true[mask]).mean()
        ece += mask.mean() * abs(acc - conf[mask].mean())
    return float(ece)


def compute_fold_metrics(y_true, y_pred, y_proba=None) -> dict[str, float]:
    labels = [0, 1, 2]
    m: dict[str, float] = {
        "accuracy": accuracy_score(y_true, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred),
        "macro_precision": precision_score(y_true, y_pred, average="macro", zero_division=0),
        "macro_recall": recall_score(y_true, y_pred, average="macro", zero_division=0),
        "macro_f1": f1_score(y_true, y_pred, average="macro", zero_division=0),
        "weighted_f1": f1_score(y_true, y_pred, average="weighted", zero_division=0),
    }
    for cls in labels:
        m[f"recall_class_{cls}"] = recall_score(
            y_true, y_pred, labels=[cls], average="macro", zero_division=0
        )
        m[f"precision_class_{cls}"] = precision_score(
            y_true, y_pred, labels=[cls], average="macro", zero_division=0
        )
    if y_proba is not None:
        try:
            auprc = []
            for cls in labels:
                y_bin = (y_true == cls).astype(int)
                if y_bin.sum() == 0:
                    continue
                auprc.append(average_precision_score(y_bin, y_proba[:, cls]))
            m["macro_auprc"] = float(np.mean(auprc)) if auprc else np.nan
            briers = [brier_score_loss((y_true == c).astype(int), y_proba[:, c]) for c in labels]
            m["brier_score"] = float(np.mean(briers))
            m["ece"] = _ece(np.asarray(y_true), y_proba)
        except Exception:
            m["macro_auprc"] = np.nan
            m["brier_score"] = np.nan
            m["ece"] = np.nan
    else:
        m["macro_auprc"] = np.nan
        m["brier_score"] = np.nan
        m["ece"] = np.nan
    return m


def _gb_pipeline(class_weighted: bool) -> Pipeline:
    return Pipeline([
        ("prep", make_preprocess()),
        ("clf", GradientBoostingClassifier(
            n_estimators=200, learning_rate=0.05, max_depth=3, random_state=RANDOM_STATE,
        )),
    ])


def _fit_model(model, X_train, y_train, model_name: str, balancing: str) -> Any:
    m = clone(model)
    apply_cw = _use_class_weight(balancing) or _use_legacy_weights(balancing)
    if model_name == "Gradient Boosting" and apply_cw:
        sw = compute_sample_weight(class_weight="balanced", y=y_train)
        m.fit(X_train, y_train, clf__sample_weight=sw)
    elif model_name == "XGBoost" and _use_class_weight(balancing):
        sw = compute_sample_weight(class_weight="balanced", y=y_train)
        m.fit(X_train, y_train, clf__sample_weight=sw)
    else:
        m.fit(X_train, y_train)
    return m


def _class_weight_kw(balancing: str) -> str | None:
    if _use_class_weight(balancing) or _use_legacy_weights(balancing):
        return "balanced"
    return None


def build_sklearn_models(balancing: str) -> dict[str, Pipeline | BaseEstimator]:
    cw = _class_weight_kw(balancing)

    models: dict[str, Any] = {
        "Majority Class": DummyClassifier(strategy="most_frequent"),
        "Stratified Random": StratifiedRandomBaseline(),
        "Multinomial Logit": Pipeline([
            ("prep", make_preprocess()),
            ("clf", LogisticRegression(
                multi_class="multinomial", solver="lbfgs", max_iter=1000,
                class_weight=cw, random_state=RANDOM_STATE,
            )),
        ]),
        "Elastic Net Logit": Pipeline([
            ("prep", make_preprocess()),
            ("clf", LogisticRegression(
                penalty="elasticnet", solver="saga", l1_ratio=0.5, max_iter=2000,
                class_weight=cw, random_state=RANDOM_STATE,
            )),
        ]),
        "SVM (RBF)": Pipeline([
            ("prep", make_preprocess()),
            ("clf", SVC(kernel="rbf", C=1.0, gamma="scale", class_weight=cw,
                        probability=True, random_state=RANDOM_STATE)),
        ]),
        "Random Forest": Pipeline([
            ("prep", make_preprocess()),
            ("clf", RandomForestClassifier(
                n_estimators=800, max_depth=12, min_samples_split=10, min_samples_leaf=5,
                max_features="sqrt", class_weight=cw, random_state=RANDOM_STATE, n_jobs=-1,
            )),
        ]),
        "Gradient Boosting": _gb_pipeline(False),
        "KNN": Pipeline([
            ("prep", make_preprocess()),
            ("clf", KNeighborsClassifier(n_neighbors=15)),
        ]),
        "MLP": Pipeline([
            ("prep", make_preprocess()),
            ("clf", MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, random_state=RANDOM_STATE)),
        ]),
    }
    return models


def build_boosting_models(balancing: str) -> dict[str, Any]:
    try:
        from xgboost import XGBClassifier
        from lightgbm import LGBMClassifier
        from catboost import CatBoostClassifier
        from imblearn.ensemble import BalancedRandomForestClassifier
    except ImportError:
        return {}

    cw = _class_weight_kw(balancing)
    use_catboost_weights = _use_class_weight(balancing)

    models = {
        "XGBoost": Pipeline([
            ("prep", make_preprocess()),
            ("clf", XGBClassifier(
                n_estimators=150, max_depth=4, learning_rate=0.05,
                objective="multi:softprob", num_class=3, eval_metric="mlogloss",
                random_state=RANDOM_STATE, n_jobs=-1, verbosity=0,
            )),
        ]),
        "LightGBM": Pipeline([
            ("prep", make_preprocess()),
            ("clf", LGBMClassifier(
                n_estimators=150, max_depth=4, learning_rate=0.05,
                class_weight=cw, random_state=RANDOM_STATE, n_jobs=-1, verbose=-1,
            )),
        ]),
        "CatBoost": Pipeline([
            ("prep", make_preprocess()),
            ("clf", CatBoostClassifier(
                iterations=150, depth=4, learning_rate=0.05, loss_function="MultiClass",
                auto_class_weights="Balanced" if use_catboost_weights else None,
                random_state=RANDOM_STATE, verbose=0,
            )),
        ]),
        "Balanced Random Forest": Pipeline([
            ("prep", make_preprocess()),
            ("clf", BalancedRandomForestClassifier(
                n_estimators=300, max_depth=12, random_state=RANDOM_STATE, n_jobs=-1,
            )),
        ]),
    }
    return models


def wrap_resampler(model, resampler) -> Pipeline:
    from imblearn.pipeline import Pipeline as ImbPipeline
    return ImbPipeline([
        ("prep", make_preprocess()),
        ("resample", resampler),
        ("clf", model.steps[-1][1] if isinstance(model, Pipeline) else model),
    ])


def build_all_models(balancing: str) -> dict[str, Any]:
    if balancing.startswith("resample_"):
        from imblearn.pipeline import Pipeline as ImbPipeline
        from imblearn.over_sampling import RandomOverSampler, SMOTE, SMOTENC
        from imblearn.under_sampling import RandomUnderSampler

        resampler_name = balancing.replace("resample_", "")
        cat_idx = [FEATURES.index(c) for c in CATEGORICAL_COLS]
        resamplers = {
            "ros": RandomOverSampler(random_state=RANDOM_STATE),
            "rus": RandomUnderSampler(random_state=RANDOM_STATE),
            "smote": SMOTE(random_state=RANDOM_STATE, k_neighbors=5),
            "smotenc": SMOTENC(categorical_features=cat_idx, random_state=RANDOM_STATE, k_neighbors=5),
        }
        res = resamplers[resampler_name]
        base = build_sklearn_models("default")
        base.update(build_boosting_models("default"))
        wrapped = {}
        for name, mdl in base.items():
            if name in ("Majority Class", "Stratified Random"):
                wrapped[name] = mdl
                continue
            if isinstance(mdl, Pipeline) and mdl.steps[-1][0] == "clf":
                steps = make_preprocess_steps() + [
                    ("resample", clone(res)),
                    ("clf", clone(mdl.steps[-1][1])),
                ]
                wrapped[name] = ImbPipeline(steps)
            else:
                wrapped[name] = mdl
        return wrapped

    models = build_sklearn_models(balancing)
    models.update(build_boosting_models(balancing))
    return models


def _predict_proba_safe(model, X) -> np.ndarray | None:
    try:
        return model.predict_proba(X)
    except Exception:
        return None


def _balancing_metadata(balancing: str, model_name: str) -> dict[str, Any]:
    from paper_C.revision.cv_config import CV_LABEL, SAMPLER_NAMES

    meta = MODEL_REGISTRY.get(model_name, {"supports_class_weight": False, "notes": ""})
    resampling = balancing.startswith("resample_")
    legacy = _use_legacy_weights(balancing)
    cw = _use_class_weight(balancing)
    class_applied = (
        (cw and meta["supports_class_weight"])
        or (legacy and meta.get("legacy_class_weight", False))
        or (model_name == "Gradient Boosting" and (cw or legacy))
        or (model_name == "XGBoost" and cw)
    )
    return {
        "n_splits": N_SPLITS,
        "n_repeats": N_REPEATS,
        "cv_label": CV_LABEL,
        "random_state": RANDOM_STATE,
        "balancing": balancing,
        "class_weight_applied": class_applied,
        "resampling_applied": resampling,
        "sampler": SAMPLER_NAMES.get(balancing),
        "supports_class_weight": meta["supports_class_weight"],
    }


def evaluate_fold(
    model_name: str,
    model,
    X_train,
    y_train,
    X_test,
    y_test,
    balancing: str,
) -> dict[str, Any]:
    fitted = _fit_model(model, X_train, y_train, model_name, balancing)
    pred = fitted.predict(X_test)
    proba = _predict_proba_safe(fitted, X_test)
    metrics = compute_fold_metrics(y_test, pred, proba)
    metrics["model"] = model_name
    metrics.update(_balancing_metadata(balancing, model_name))
    return metrics


def run_repeated_cv(
    X: pd.DataFrame,
    y: pd.Series,
    balancing_settings: list[str] | None = None,
    n_splits: int | None = None,
    n_repeats: int | None = None,
    model_filter: list[str] | None = None,
) -> pd.DataFrame:
    n_splits = n_splits or N_SPLITS
    n_repeats = n_repeats or N_REPEATS
    if balancing_settings is None:
        balancing_settings = ["default", "class_weighted"]

    rskf = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats, random_state=RANDOM_STATE)
    rows = []
    splits = list(rskf.split(X, y))
    for balancing in balancing_settings:
        models = build_all_models(balancing)
        if model_filter:
            models = {k: v for k, v in models.items() if k in model_filter}
        print(f"  balancing={balancing}, models={len(models)}, folds={len(splits)}", flush=True)
        for name in models:
            mdl = models[name]
            for fold_idx, (tr, te) in enumerate(splits):
                try:
                    m = evaluate_fold(name, mdl, X.iloc[tr], y.iloc[tr], X.iloc[te], y.iloc[te], balancing)
                    m["fold"] = fold_idx
                    m["repeat"] = fold_idx // n_splits
                    m["cv_split"] = fold_idx % n_splits
                    rows.append(m)
                except Exception as exc:
                    row = {"model": name, "fold": fold_idx, "error": str(exc)}
                    row.update(_balancing_metadata(balancing, name))
                    rows.append(row)
            print(f"    done {name}", flush=True)
    return pd.DataFrame(rows)


def summarize_cv_results(df: pd.DataFrame) -> pd.DataFrame:
    meta_cols = {
        "model", "balancing", "fold", "repeat", "cv_split", "error",
        "n_splits", "n_repeats", "cv_label", "random_state",
        "class_weight_applied", "resampling_applied", "sampler", "supports_class_weight",
    }
    metric_cols = [
        c for c in df.columns
        if c not in meta_cols and pd.api.types.is_numeric_dtype(df[c])
    ]
    ok = df[df["error"].isna()] if "error" in df.columns else df
    summary = (
        ok.groupby(["balancing", "model"])[metric_cols]
        .agg(["mean", "std"])
        .reset_index()
    )
    summary.columns = [
        "_".join(c).strip("_") if isinstance(c, tuple) else c for c in summary.columns
    ]
    return summary


def run_legacy_holdout(X, y) -> pd.DataFrame:
    from paper_C.run_analysis import build_models, model_metrics  # noqa: E402
    from sklearn.utils.class_weight import compute_sample_weight as csw

    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )
    rows = []
    for name, model in build_models().items():
        if name == "Gradient Boosting":
            sw = csw(class_weight="balanced", y=y_tr)
            model.fit(X_tr, y_tr, clf__sample_weight=sw)
        else:
            model.fit(X_tr, y_tr)
        pred = model.predict(X_te)
        rows.append({"model": name, **model_metrics(y_te, pred), "split": "holdout_legacy"})
    return pd.DataFrame(rows)


def bootstrap_ci(values: np.ndarray, n_boot: int = 1000, alpha: float = 0.05) -> tuple[float, float]:
    rng = np.random.RandomState(RANDOM_STATE)
    boots = [rng.choice(values, size=len(values), replace=True).mean() for _ in range(n_boot)]
    return float(np.percentile(boots, 100 * alpha / 2)), float(np.percentile(boots, 100 * (1 - alpha / 2)))


def rank_models(df: pd.DataFrame, metric: str) -> pd.DataFrame:
    ok = df[df["error"].isna()] if "error" in df.columns else df
    ranked = (
        ok.groupby(["balancing", "model"])[metric]
        .mean()
        .reset_index()
        .sort_values(metric, ascending=False)
    )
    ranked["rank"] = range(1, len(ranked) + 1)
    return ranked
