# Experiment Registry and Reporting

Each run should be identifiable and reproducible. Use one folder per experiment or one row per run in a machine-readable registry.

## Run naming

Suggested: `EXP-YYYYMMDD-dataset-representation-model-seed`.

## Experiment card

| Field | Value |
|---|---|
| Experiment ID | |
| Git commit | |
| Research question | |
| Hypothesis / expected observation | |
| Dataset + version + licence | |
| Split file/hash + seed | |
| Embedding model/revision | |
| Embedding dimension/pooling | |
| Preprocessing/reduction | |
| Classifier/framework/version | |
| Hyperparameters | |
| Backend (simulator/hardware) | |
| Qubits/depth/shots/circuit evaluations | |
| Hardware/software environment | |
| Run command/config | |
| Metrics | |
| Runtime breakdown | |
| Output artifact paths/hashes | |
| Deviations from protocol | |
| Limitations/notes | |

## Results table template

| Model | Representation | Accuracy | Balanced accuracy | Macro-F1 | Weighted-F1 | Train time | Inference time | Resource notes |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Dummy baseline | | | | | | | | |
| Logistic regression | | | | | | | | |
| Linear SVM | | | | | | | | |
| Classical nonlinear | | | | | | | | |
| Quantum/hybrid candidate | | | | | | | | |

Leave unavailable results blank; never invent or estimate an experiment result.

## Required outputs

- Run configuration (YAML/JSON).
- Environment/package versions.
- Dataset/split manifest without restricted raw data.
- Metrics CSV/JSON and predictions keyed by anonymous example ID.
- Confusion matrix and summary plots.
- Runtime/resource log.
- Short interpretation, failure analysis, and limitations.

## Interpretation checklist

- Did the experiment answer its stated question?
- Are differences larger than run-to-run variability?
- Are error patterns meaningfully different?
- Was the compute budget comparable?
- Were quantum encoding and circuit costs included?
- Are conclusions restricted to the evidence?
- Can a clean environment reproduce the run?
