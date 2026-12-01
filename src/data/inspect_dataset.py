"""Audit a CSV text-classification dataset before preprocessing.

Usage:
    python src/data/inspect_dataset.py --csv path/to/data.csv --text-column text --label-column label

This script reports metadata only; it does not modify or redistribute the source data.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def audit(csv_path: Path, text_column: str, label_column: str) -> None:
    frame = pd.read_csv(csv_path)
    missing = [name for name in (text_column, label_column) if name not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}. Available: {list(frame.columns)}")

    text = frame[text_column].fillna("").astype(str)
    labels = frame[label_column]
    lengths = text.str.len()

    print(f"Rows: {len(frame)}")
    print(f"Columns: {list(frame.columns)}")
    print(f"Missing text: {frame[text_column].isna().sum()}")
    print(f"Missing labels: {labels.isna().sum()}")
    print(f"Duplicate full rows: {frame.duplicated().sum()}")
    print(f"Duplicate text values: {text.duplicated().sum()}")
    print("\nClass counts:")
    print(labels.value_counts(dropna=False).to_string())
    print("\nText length (characters):")
    print(lengths.describe().to_string())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True, type=Path)
    parser.add_argument("--text-column", required=True)
    parser.add_argument("--label-column", required=True)
    args = parser.parse_args()
    audit(args.csv, args.text_column, args.label_column)


if __name__ == "__main__":
    main()
