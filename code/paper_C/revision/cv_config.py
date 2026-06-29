"""Shared cross-validation configuration for revision pipeline."""
from __future__ import annotations

N_SPLITS = 5
N_REPEATS = 5
RANDOM_STATE = 42
CV_LABEL = "5x5 repeated stratified CV"

RESAMPLE_CORE_MODELS = [
    "Multinomial Logit",
    "Random Forest",
    "Gradient Boosting",
    "XGBoost",
    "LightGBM",
    "CatBoost",
    "Balanced Random Forest",
]

RESAMPLING_SETTINGS = [
    "default",
    "class_weighted",
    "resample_ros",
    "resample_rus",
    "resample_smote",
    "resample_smotenc",
]

SAMPLER_NAMES = {
    "default": None,
    "class_weighted": None,
    "resample_ros": "RandomOverSampler",
    "resample_rus": "RandomUnderSampler",
    "resample_smote": "SMOTE",
    "resample_smotenc": "SMOTENC",
}
