# Execution Plan — Mentor Review by 31 December 2026

**Direction:** text classification using LLM embeddings and classical/quantum/hybrid classifiers.  
**Data:** public datasets.  
**Deliverable:** mentor-ready proposal and reproducible pilot, not a guaranteed positive result.

## 1–7 December — Literature and question validation
- Search and screen primary studies and surveys.
- Build a paper extraction matrix.
- Identify existing quantum/hybrid text-classification work and credible baselines.
- Define a defensible gap or revise the question.
- Draft a one-page problem statement.

**Exit:** cited evidence supports a narrow and feasible research question.

## 8–14 December — Dataset and embedding pipeline
- Shortlist public datasets; verify source, licence and terms.
- Audit labels, class balance, duplicates, missing data and text lengths.
- Freeze split strategy and save split IDs.
- Implement minimal text cleaning and fixed-model embedding generation.
- Cache vectors with provenance and inspect dimensions, norms and missing values.

**Exit:** dataset card, split manifest, preprocessing and embedding artifacts.

## 15–18 December — Classical baselines and reduction
- Implement dummy, logistic regression and linear SVM baselines.
- Add a suitable nonlinear baseline if justified.
- Fit scaling/reduction on training data only.
- Choose a reduced feature dimension using validation protocol and compute constraints.

**Exit:** credible baseline results and a justified feature representation.

## 19–23 December — Quantum/hybrid pilot
- Select one method based on literature and feasibility.
- Document encoding, circuit, qubit count, shots and backend.
- Run a small-scale pilot on the same split.
- Log circuit evaluations, runtime and resource limits.
- Repeat seeds where feasible.

**Exit:** runnable pilot and transparent resource report, even if performance is weak.

## 24–27 December — Matched evaluation
- Evaluate frozen models on the untouched test set.
- Report metrics, per-class results, uncertainty and confusion matrices.
- Compare predictive quality and end-to-end cost.
- Analyze errors and threats to validity.
- Report negative or inconclusive results.

**Exit:** complete results package.

## 28–31 December — Mentor package
- Finalize background, question and evidence-backed gap.
- Summarize dataset, models, protocol and results.
- Include limitations, ethics/licence and reproducibility instructions.
- List unresolved choices and next steps.
- Prepare a short presentation and mentor-review README.

**Exit:** versioned mentor-review package.

## Priority if time/compute is constrained

1. Literature verification and valid framing.
2. Dataset provenance, splits and leakage controls.
3. Embeddings and classical baselines.
4. One minimal quantum/hybrid pilot.
5. Complete reporting.

Reduce model count or dataset size transparently; do not skip baselines or tune on the test set.
