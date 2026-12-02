# EXP-001 — Four-feature / four-qubit QSVC pilot

## Research question
On a small balanced AG News pilot, how does a shot-based four-qubit quantum-kernel SVM compare with Logistic Regression and an RBF SVM when all receive the same four-dimensional PCA representation of fixed sentence-transformer embeddings?

This is a pipeline-validation pilot, not evidence of quantum advantage.

## Locked configuration

| Parameter | Value |
|---|---|
| Dataset candidate | \`fancyzhx/ag_news\` |
| Encoder | \`sentence-transformers/all-MiniLM-L6-v2\` |
| Train | 20 examples/class (80 total) |
| Test | 8 examples/class (32 total) |
| Embeddings | L2-normalized |
| PCA | 4 components; fit on training data only |
| Qubits | 4 |
| Feature map | ZZ feature map |
| Repetitions | 2 |
| Entanglement | Linear |
| Fidelity | Compute-uncompute |
| Simulator | Aer SamplerV2, statevector |
| Shots | 1,024 per circuit execution |
| Classifier | QSVC, C=1.0 |
| Classical baselines | Logistic Regression, RBF SVM |
| Seed | 42 |

## Why the pilot is small
A quantum kernel requires many circuit evaluations. For \(n\) training examples, a full training kernel matrix has \(n^2\) entries; test evaluation adds a test-by-train matrix. The small balanced sample makes the first run manageable. Do not interpret its scores as final benchmark results.

## Environment and installation
Use CPython 3.12 (64-bit) in a clean environment. Qiskit Machine Learning 0.9 uses Qiskit V2 primitives. The script explicitly configures Aer SamplerV2 with 1,024 shots.

\`\`\`powershell
py -3.12 -m venv .venv-exp001
.\\.venv-exp001\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-exp001.txt
\`\`\`

If activation is blocked, for the current PowerShell process only:

\`\`\`powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\.venv-exp001\\Scripts\\Activate.ps1
\`\`\`

Verify imports:

\`\`\`powershell
python -c "import qiskit, qiskit_aer, qiskit_machine_learning, sentence_transformers; print(qiskit.__version__, qiskit_aer.__version__, qiskit_machine_learning.__version__)"
\`\`\`

## Run

\`\`\`powershell
python src/experiments/run_exp001_qsvc.py --config configs/exp001.yaml
\`\`\`

The first run downloads AG News and the sentence-transformer model; internet access is required. It can take longer than subsequent runs.

## Artifacts
Each execution creates a timestamped folder under \`artifacts/exp001/\`:

- \`run_config.json\`: parameters, versions, PCA variance, clipping counts and timing.
- \`dataset_manifest.json\`: source split sizes, cleaning report, pilot counts and hashes.
- \`model_comparison.csv\`: accuracy, balanced accuracy, macro/weighted F1 and timings.
- \`predictions.csv\`: anonymous test row IDs, true labels and all model predictions.
- Per-model \`*_metrics.json\` and \`*_confusion_matrix.png\`.
- \`model_metric_comparison.png\`.

Artifacts are ignored by Git. Do not commit raw text, embeddings or restricted dataset data without checking source terms.

## Methodology safeguards
1. Training and test examples are sampled from their predefined source splits.
2. Text is whitespace-normalized; exact normalized text overlap across source splits is removed from test and recorded.
3. The same fixed sentence encoder generates train and test embeddings.
4. StandardScaler and PCA are fitted on training embeddings only.
5. Classical features and quantum angle scaling are each fitted on training PCA scores only.
6. The held-out PCA scores are clipped to the training-derived quantum angle range; clipping counts are recorded.
7. All models receive the same four PCA components; only model-specific scaling differs.
8. Sampler shots are 1,024 per circuit execution, not total shots across the complete experiment.
9. QSVC fit and prediction times include the respective kernel circuit evaluations.
10. This is a simulator experiment, not quantum hardware execution.
11. Verify dataset provenance and licence independently before publication or redistribution.

## Interpretation
Report accuracy, balanced accuracy, macro F1, confusion matrices and runtime together. Repeat with additional seeds and larger sample sizes before drawing conclusions. Include circuit/kernel evaluation cost and clearly distinguish simulator from hardware results.
