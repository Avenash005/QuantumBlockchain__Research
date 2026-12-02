"""EXP-001: four-feature PCA + four-qubit shot-based QSVC pilot.

Run from repository root:
  python src/experiments/run_exp001_qsvc.py --config configs/exp001.yaml

This intentionally small balanced pilot validates the pipeline; it is not a
final benchmark or evidence of quantum advantage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
import yaml
from datasets import load_dataset
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, balanced_accuracy_score, classification_report,
    confusion_matrix, f1_score,
)
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.svm import SVC

from qiskit import __version__ as qiskit_version
from qiskit.circuit.library import zz_feature_map
from qiskit_aer import __version__ as aer_version
from qiskit_aer.primitives import SamplerV2
from qiskit_machine_learning import __version__ as qml_version
from qiskit_machine_learning.algorithms import QSVC
from qiskit_machine_learning.kernels import FidelityQuantumKernel
from qiskit_machine_learning.state_fidelities import ComputeUncompute


def digest_frame(frame: pd.DataFrame) -> str:
    raw = pd.util.hash_pandas_object(frame[["clean_text", "label"]], index=False).values.tobytes()
    return hashlib.sha256(raw).hexdigest()


def clean(frame: pd.DataFrame, text_col: str, label_col: str) -> tuple[pd.DataFrame, dict]:
    report = {
        "rows_before": len(frame),
        "missing_text": int(frame[text_col].isna().sum()),
        "missing_label": int(frame[label_col].isna().sum()),
    }
    data = frame[[text_col, label_col]].dropna().copy()
    data["clean_text"] = data[text_col].astype(str).str.replace(r"\s+", " ", regex=True).str.strip()
    report["empty_text_removed"] = int((data["clean_text"] == "").sum())
    data = data[data["clean_text"] != ""]
    report["duplicate_text_label_pairs_removed"] = int(data.duplicated(["clean_text", label_col]).sum())
    data = data.drop_duplicates(["clean_text", label_col]).rename(columns={label_col: "label"})
    data = data.reset_index(drop=True)
    report["rows_after"] = len(data)
    return data, report


def balanced_sample(data: pd.DataFrame, per_class: int, seed: int) -> pd.DataFrame:
    counts = data["label"].value_counts()
    if (counts < per_class).any():
        raise ValueError(f"Insufficient class counts for {per_class} per class: {counts.to_dict()}")
    return (data.groupby("label", group_keys=False).sample(n=per_class, random_state=seed)
            .sample(frac=1, random_state=seed).reset_index(drop=True))


def metrics(y_true: np.ndarray, y_pred: np.ndarray, labels: list[int]) -> dict:
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "weighted_f1": float(f1_score(y_true, y_pred, average="weighted", zero_division=0)),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        "classification_report": classification_report(
            y_true, y_pred, labels=labels, output_dict=True, zero_division=0
        ),
    }


def save_cm(matrix: list[list[int]], names: list[str], title: str, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6, 5))
    image = ax.imshow(matrix, interpolation="nearest")
    fig.colorbar(image, ax=ax)
    ax.set(xticks=np.arange(len(names)), yticks=np.arange(len(names)),
           xticklabels=names, yticklabels=names,
           xlabel="Predicted", ylabel="Actual", title=title)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    threshold = max(max(row) for row in matrix) / 2
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            ax.text(j, i, str(value), ha="center", va="center",
                    color="white" if value > threshold else "black")
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/exp001.yaml"))
    args = parser.parse_args()
    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    seed = int(cfg["experiment"]["seed"])
    random.seed(seed)
    np.random.seed(seed)

    run_id = f'{cfg["experiment"]["id"]}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}'
    out = Path(cfg["experiment"]["output_dir"]) / run_id
    out.mkdir(parents=True, exist_ok=True)
    total_start = time.perf_counter()

    dc = cfg["dataset"]
    print("[1/7] Downloading/loading public dataset")
    ds = load_dataset(dc["id"])
    raw_train, raw_test = ds["train"].to_pandas(), ds["test"].to_pandas()
    train, train_clean_report = clean(raw_train, dc["text_column"], dc["label_column"])
    test, test_clean_report = clean(raw_test, dc["text_column"], dc["label_column"])

    train_texts = set(train["clean_text"])
    overlap = test["clean_text"].isin(train_texts)
    overlap_removed = int(overlap.sum())
    test = test.loc[~overlap].reset_index(drop=True)

    train = balanced_sample(train, int(dc["train_examples_per_class"]), seed)
    test = balanced_sample(test, int(dc["test_examples_per_class"]), seed + 1)
    y_train = train["label"].to_numpy(dtype=int)
    y_test = test["label"].to_numpy(dtype=int)
    class_ids = sorted(np.unique(y_train).tolist())
    if sorted(np.unique(y_test).tolist()) != class_ids:
        raise ValueError("Train/test class sets differ.")
    names_map = {int(k): str(v) for k, v in dc["label_names"].items()}
    class_names = [names_map[i] for i in class_ids]

    print("[2/7] Generating fixed sentence-transformer embeddings")
    encoder = SentenceTransformer(cfg["embeddings"]["model"])
    emb_start = time.perf_counter()
    x_train_raw = encoder.encode(
        train["clean_text"].tolist(), batch_size=int(cfg["embeddings"]["batch_size"]),
        show_progress_bar=True, convert_to_numpy=True,
        normalize_embeddings=bool(cfg["embeddings"]["normalize_embeddings"]),
    )
    x_test_raw = encoder.encode(
        test["clean_text"].tolist(), batch_size=int(cfg["embeddings"]["batch_size"]),
        show_progress_bar=True, convert_to_numpy=True,
        normalize_embeddings=bool(cfg["embeddings"]["normalize_embeddings"]),
    )
    embedding_seconds = time.perf_counter() - emb_start

    print("[3/7] Fitting scaler and PCA on training embeddings only")
    base_scaler = StandardScaler()
    train_scaled = base_scaler.fit_transform(x_train_raw)
    test_scaled = base_scaler.transform(x_test_raw)
    n_components = int(cfg["preprocessing"]["pca_components"])
    if n_components != 4:
        raise ValueError("EXP-001 is locked to exactly four PCA features / qubits.")
    pca = PCA(n_components=n_components, random_state=seed)
    train_pca = pca.fit_transform(train_scaled)
    test_pca = pca.transform(test_scaled)

    classical_scaler = StandardScaler()
    x_train_classical = classical_scaler.fit_transform(train_pca)
    x_test_classical = classical_scaler.transform(test_pca)

    # Train-only min-max mapping to rotation angles. Clip held-out values to
    # the supported interval; count clipping so out-of-range test values are visible.
    lo = float(cfg["preprocessing"]["quantum_angle_min"])
    hi = float(cfg["preprocessing"]["quantum_angle_max"])
    angle_scaler = MinMaxScaler(feature_range=(lo, hi), clip=True)
    x_train_quantum = angle_scaler.fit_transform(train_pca)
    x_test_quantum = angle_scaler.transform(test_pca)
    clip_low = int((test_pca < angle_scaler.data_min_).sum())
    clip_high = int((test_pca > angle_scaler.data_max_).sum())

    print("[4/7] Training classical baselines")
    rows, predictions = [], {}
    models = [
        ("LogisticRegression", LogisticRegression(
            C=float(cfg["classical"]["logistic_regression_C"]),
            max_iter=2000, random_state=seed)),
        ("ClassicalSVM_RBF", SVC(
            kernel=str(cfg["classical"]["svm_kernel"]),
            C=float(cfg["classical"]["svm_C"]), random_state=seed)),
    ]
    for name, model in models:
        t0 = time.perf_counter()
        model.fit(x_train_classical, y_train)
        fit_s = time.perf_counter() - t0
        t0 = time.perf_counter()
        pred = model.predict(x_test_classical)
        pred_s = time.perf_counter() - t0
        result = metrics(y_test, pred, class_ids)
        predictions[name] = pred
        rows.append({"model": name, **{k: result[k] for k in
            ("accuracy", "balanced_accuracy", "macro_f1", "weighted_f1")},
            "fit_seconds": fit_s, "predict_seconds": pred_s, "shots_per_circuit": None})
        (out / f"{name.lower()}_metrics.json").write_text(json.dumps(result, indent=2))
        save_cm(result["confusion_matrix"], class_names, name, out / f"{name.lower()}_confusion_matrix.png")

    print("[5/7] Configuring shot-based Aer SamplerV2 and ZZ fidelity kernel")
    sampler = SamplerV2(
        default_shots=int(cfg["quantum"]["shots"]),
        seed=seed,
        options={"backend_options": {"method": str(cfg["quantum"]["simulator_method"])}},
    )
    fidelity = ComputeUncompute(sampler=sampler)
    feature_map = zz_feature_map(
        feature_dimension=4,
        reps=int(cfg["quantum"]["reps"]),
        entanglement=str(cfg["quantum"]["entanglement"]),
    )
    kernel = FidelityQuantumKernel(
        feature_map=feature_map, fidelity=fidelity,
        enforce_psd=True, evaluate_duplicates="off_diagonal",
    )

    print("[6/7] Fitting and evaluating QSVC; times include kernel circuit evaluations")
    qsvc = QSVC(quantum_kernel=kernel, C=float(cfg["quantum"]["C"]))
    t0 = time.perf_counter()
    qsvc.fit(x_train_quantum, y_train)
    q_fit_s = time.perf_counter() - t0
    t0 = time.perf_counter()
    q_pred = qsvc.predict(x_test_quantum)
    q_pred_s = time.perf_counter() - t0
    q_result = metrics(y_test, q_pred, class_ids)
    predictions["QSVC_ZZFeatureMap"] = q_pred
    rows.append({"model": "QSVC_ZZFeatureMap", **{k: q_result[k] for k in
        ("accuracy", "balanced_accuracy", "macro_f1", "weighted_f1")},
        "fit_seconds": q_fit_s, "predict_seconds": q_pred_s,
        "shots_per_circuit": int(cfg["quantum"]["shots"])})
    (out / "qsvc_metrics.json").write_text(json.dumps(q_result, indent=2))
    save_cm(q_result["confusion_matrix"], class_names, "QSVC", out / "qsvc_confusion_matrix.png")

    print("[7/7] Writing experiment artifacts and plots")
    comparison = pd.DataFrame(rows)
    comparison.to_csv(out / "model_comparison.csv", index=False)
    pred_frame = pd.DataFrame({
        "example_id": [f"test-{i:04d}" for i in range(len(y_test))],
        "true_label": y_test,
        "true_category": [names_map[int(x)] for x in y_test],
    })
    for name, pred in predictions.items():
        pred_frame[f"pred_{name}"] = pred
    pred_frame.to_csv(out / "predictions.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    comparison.plot(x="model", y=["accuracy", "macro_f1", "balanced_accuracy"], kind="bar", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Score")
    ax.set_title("EXP-001 model metric comparison")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    fig.savefig(out / "model_metric_comparison.png", dpi=180)
    plt.close(fig)

    dataset_manifest = {
        "dataset_id": dc["id"],
        "source_train_rows": len(raw_train), "source_test_rows": len(raw_test),
        "train_cleaning": train_clean_report, "test_cleaning": test_clean_report,
        "exact_text_overlap_removed_from_test": overlap_removed,
        "pilot_train_rows": len(train), "pilot_test_rows": len(test),
        "train_class_counts": train["label"].value_counts().sort_index().to_dict(),
        "test_class_counts": test["label"].value_counts().sort_index().to_dict(),
        "train_sample_sha256": digest_frame(train),
        "test_sample_sha256": digest_frame(test),
        "license_note": "Verify dataset provenance and licence independently before publication or redistribution.",
    }
    (out / "dataset_manifest.json").write_text(json.dumps(dataset_manifest, indent=2, default=str))

    run_config = {
        **cfg,
        "run_id": run_id, "created_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "platform": platform.platform(),
        "numpy": np.__version__, "pandas": pd.__version__, "scikit_learn": sklearn.__version__,
        "qiskit": qiskit_version, "qiskit_aer": aer_version,
        "qiskit_machine_learning": qml_version,
        "embedding_model": cfg["embeddings"]["model"],
        "embedding_dimension": int(x_train_raw.shape[1]),
        "pca_explained_variance_ratio": pca.explained_variance_ratio_.tolist(),
        "pca_total_explained_variance": float(pca.explained_variance_ratio_.sum()),
        "num_qubits": int(feature_map.num_qubits), "shots_per_circuit": int(cfg["quantum"]["shots"]),
        "test_pca_values_clipped_below_training_min": clip_low,
        "test_pca_values_clipped_above_training_max": clip_high,
        "embedding_generation_seconds": embedding_seconds,
        "qsvc_fit_seconds_includes_training_kernel_evaluation": True,
        "qsvc_predict_seconds_includes_test_kernel_evaluation": True,
        "total_wall_seconds": time.perf_counter() - total_start,
        "pilot_only_not_quantum_advantage_evidence": True,
    }
    (out / "run_config.json").write_text(json.dumps(run_config, indent=2, default=str))
    print(comparison.to_string(index=False))
    print(f"Total wall time: {run_config['total_wall_seconds']:.2f} s")
    print(f"Saved run to: {out.resolve()}")


if __name__ == "__main__":
    main()
