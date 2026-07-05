import json
import logging
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score

from .config import load_config, FEATURE_COLUMNS, GOOD_ACCURACY, DRIFT_ALERT
from .data import load_data, clean_data
from .features import add_features, add_target
from .model import build_model
from .metrics import compute_metrics
from .plots import save_fare_histogram

log = logging.getLogger("taxiflow")


def split_train_test(df, train_fraction):
    features = df[FEATURE_COLUMNS].values
    target = df["target"].values
    cut = int(len(features) * train_fraction)
    return features[:cut], features[cut:], target[:cut], target[cut:]


def check_drift(train_features, test_features):
    drift = np.abs(train_features.mean(axis=0) - test_features.mean(axis=0))
    if drift.max() > DRIFT_ALERT:
        log.warning("possible feature drift: %s", drift)


def save_results(output_dir, test_target, predictions, metrics):
    pd.DataFrame({"actual": test_target, "predicted": predictions}).to_csv(
        output_dir / "results.csv", index=False
    )
    (output_dir / "metrics.json").write_text(json.dumps(metrics, indent=2))


def report_metrics(metrics, accuracy):
    for name, value in metrics.items():
        log.info("%s: %.4f", name, value)
    log.info("model is good" if accuracy >= GOOD_ACCURACY else "model is bad")


def run_pipeline(config=None):
    if config is None:
        config = load_config()

    output_dir = Path(config.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_trips = load_data(config.data_path)
    save_fare_histogram(raw_trips, output_dir / "fares.png")

    trips = clean_data(raw_trips)
    trips = add_features(trips)
    trips = add_target(trips, config.tip_threshold)

    train_features, test_features, train_target, test_target = split_train_test(
        trips, config.train_fraction
    )
    check_drift(train_features, test_features)

    model = build_model(config.model)
    model.fit(train_features, train_target)
    predictions = model.predict(test_features)

    accuracy = float(accuracy_score(test_target, predictions))
    metrics = {"accuracy": accuracy, **compute_metrics(test_target, predictions)}

    save_results(output_dir, test_target, predictions, metrics)
    report_metrics(metrics, accuracy)
    return metrics
