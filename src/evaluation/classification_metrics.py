"""Compute standard classification metrics from saved labels and predictions."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--y-true", type=Path, required=True)
    parser.add_argument("--y-pred", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("metrics.json"))
    args = parser.parse_args()

    y_true = np.load(args.y_true, allow_pickle=False)
    y_pred = np.load(args.y_pred, allow_pickle=False)
    if y_true.shape != y_pred.shape:
        raise ValueError("True and predicted label arrays must have the same shape.")

    result = {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro")),
        "weighted_f1": float(f1_score(y_true, y_pred, average="weighted")),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
        "classification_report": classification_report(
            y_true, y_pred, output_dict=True, zero_division=0
        ),
    }
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "classification_report"}, indent=2))


if __name__ == "__main__":
    main()
