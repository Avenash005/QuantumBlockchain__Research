"""Fit PCA on training embeddings only and transform held-out partitions.

Input files are NumPy .npy matrices with rows aligned to saved split manifests.
Do not use this helper before a leakage-safe train/validation/test split exists.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", type=Path, required=True)
    parser.add_argument("--valid", type=Path, required=True)
    parser.add_argument("--test", type=Path, required=True)
    parser.add_argument("--components", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    train = np.load(args.train)
    valid = np.load(args.valid)
    test = np.load(args.test)
    if not (train.ndim == valid.ndim == test.ndim == 2):
        raise ValueError("All input arrays must be 2D matrices.")
    if not (train.shape[1] == valid.shape[1] == test.shape[1]):
        raise ValueError("Train/validation/test feature dimensions must match.")
    if not 1 <= args.components <= min(train.shape):
        raise ValueError("components must be between 1 and min(train.shape).")

    scaler = StandardScaler()
    train_scaled = scaler.fit_transform(train)
    valid_scaled = scaler.transform(valid)
    test_scaled = scaler.transform(test)

    pca = PCA(n_components=args.components, random_state=42)
    train_reduced = pca.fit_transform(train_scaled)
    valid_reduced = pca.transform(valid_scaled)
    test_reduced = pca.transform(test_scaled)

    args.output.mkdir(parents=True, exist_ok=True)
    np.save(args.output / "train_reduced.npy", train_reduced)
    np.save(args.output / "valid_reduced.npy", valid_reduced)
    np.save(args.output / "test_reduced.npy", test_reduced)
    np.save(args.output / "explained_variance_ratio.npy", pca.explained_variance_ratio_)
    print(f"Output: {args.output}")
    print(f"Total explained variance: {pca.explained_variance_ratio_.sum():.6f}")


if __name__ == "__main__":
    main()
