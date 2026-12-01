# Experimental Methodology

This document is the protocol template. Fill and freeze it before final test evaluation.

## 1. Study design

A controlled, empirical comparison of classifiers operating on the same fixed text embeddings, with a separate analysis of representation and reduction choices.

## 2. Data and splits

- Dataset and version:
- Source/citation/licence:
- Inclusion/exclusion rules:
- Split strategy and saved indices:
- Random seed(s):
- Grouping/deduplication policy:
- Primary metric:
- Secondary metrics:

Keep the test partition isolated. No test-driven feature selection or tuning.

## 3. Embedding stage

- Encoder model and exact revision:
- Tokenizer/version:
- Pooling method:
- Max token length/truncation:
- Vector dimension:
- Normalization:
- Precision/device:
- Caching key and text hash:
- Missing/failed rows:

Generate each example's embedding without access to its label beyond the dataset record. If the embedding encoder is fine-tuned, define the training-only protocol and keep test data out of fitting.

## 4. Preprocessing and dimensionality reduction

Evaluate a transparent set of options, such as standardization and PCA. Compare raw/reduced dimensions only where computationally practical. Fit all transformations on training data and apply the saved transform to validation/test data. Explain how the chosen reduced dimension maps to the qubit/feature budget.

Do not assume PCA is always appropriate; check whether scaling and the representation make sense. Preserve explained variance and fit metadata.

## 5. Classical reference models

At minimum, consider:
- Majority-class / stratified dummy classifier as a sanity check.
- Logistic regression.
- Linear SVM.
- RBF SVM or another suitable nonlinear classical model.

Use validation data or nested cross-validation for hyperparameter selection. Give baselines a reasonable, documented tuning budget. Report the selected hyperparameters and fit time.

## 6. Quantum/hybrid candidates

Choose after literature review and implementation feasibility assessment. A quantum-kernel SVM is a plausible initial candidate because it gives a clear kernel-based comparison; it is not mandatory.

For each candidate record:
- Framework and version (for example, PennyLane, Qiskit, or another justified stack).
- Simulator/hardware backend and version.
- Qubit count and data-encoding map.
- Circuit diagram, ansatz/feature-map definition, depth and entanglement pattern.
- Shots/measurement configuration, noise model, precision.
- Kernel construction and positive-semidefinite handling if relevant.
- Classical optimizer, initialization, stopping criteria, and tuning budget.
- Number of circuit evaluations and total quantum jobs.
- End-to-end, training, and inference time.
- Memory and hardware resources.

A classical state-vector simulator has exponential state storage in qubit count; set a realistic budget. Never describe simulation as quantum hardware execution.

## 7. Metrics

Primary candidate: macro-F1 for an imbalanced classification task; finalize after the dataset is chosen.

Report:
- Accuracy and balanced accuracy.
- Macro-F1 and weighted-F1.
- Per-class precision, recall and F1.
- Confusion matrix.
- Repeated-seed mean and standard deviation or confidence intervals.
- Runtime split by embedding, preprocessing/reduction, training and inference.
- Resource counts: qubits, circuit depth, shots, circuit evaluations, backend.
- Model size/memory where meaningful.

For paired predictions, consider bootstrap confidence intervals and an appropriate paired test (for example, McNemar's test for two classifiers on the same fixed test examples). State assumptions and avoid p-hacking. Statistical tests do not replace effect sizes and uncertainty intervals.

## 8. Fairness and validity checks

- Same dataset records, splits and embedding matrix for matched classifiers.
- Comparable validation/tuning effort.
- Baselines include strong classical alternatives, not only weak straw models.
- Check class imbalance and per-class errors.
- Check duplicates, leakage and label artefacts.
- Repeat stochastic runs.
- Account for preprocessing and encoding overhead.
- Separate ideal simulation, noisy simulation, and hardware.
- Avoid broad conclusions from one dataset or small test set.

## 9. Reproducibility manifest

Record git commit, Python version, OS, CPU/GPU, RAM, package lock, dataset version, model revision, seeds, split hashes, configuration, output artifact hashes, and exact run command. Store results in CSV/JSON, not only screenshots.

## 10. Protocol freeze

Before final test evaluation, save the finalized protocol, primary metric, model selection rule, and experiment configuration. Any later changes must be logged with rationale and whether they were made before or after test access.
