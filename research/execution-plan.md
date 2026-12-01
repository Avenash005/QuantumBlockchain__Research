# Execution Plan — Mentor Review by 31 December 2026

**Research direction:** text classification using LLM embeddings and classical/quantum/hybrid classifiers.  
**Dataset approach:** public.  
**Target deliverable:** mentor-ready proposal and reproducible pilot, not a guaranteed positive result.

## Work packages

### WP1 — Literature and question validation (1–7 December)

- Search and screen papers using the literature-review protocol.
- Build the paper extraction table.
- Identify existing quantum/hybrid text-classification studies and credible classical baselines.
- Identify candidate gap, or narrow/revise the question if no defensible gap exists.
- Produce a one-page problem statement and mentor questions.

**Exit:** cited evidence supports the chosen task and a feasible comparison.

### WP2 — Dataset and representation pipeline (8–14 December)

- Compare public dataset candidates and verify provenance/licence.
- Audit sample counts, labels, imbalance, duplicates, missing data and text lengths.
- Freeze split strategy and record IDs/indices.
- Implement minimal cleaning and embedding generation.
- Cache embeddings with model and data provenance metadata.
- Inspect vector dimensions, norms, missing values and basic distribution.

**Exit:** dataset card, split manifest, embedding matrix and reproducible preprocessing.

### WP3 — Classical baselines and reduction (15–18 December)

- Build dummy, logistic regression and linear SVM baselines.
- Add one suitable nonlinear baseline when justified.
- Fit scaler/reduction using training data only.
- Compare a small set of reduced dimensions based on a validation protocol.
- Freeze the primary dimension for the quantum pilot.

**Exit:** credible baseline metrics and selected representation with rationale.

### WP4 — Quantum/hybrid pilot (19–23 December)

- Select one approach based on literature and compute feasibility.
- Document encoding, circuit, qubit count, shots and simulator.
- Run small-scale training/evaluation using the same splits.
- Log circuit evaluations, execution time and resource constraints.
- Repeat seeds where feasible.

**Exit:** runnable quantum/hybrid pilot and transparent resource report, even if performance is weak.

### WP5 — Matched evaluation and analysis (24–27 December)

- Evaluate frozen models on the untouched test set.
- Produce metrics, per-class results, confusion matrices and uncertainty.
- Compare predictive quality and end-to-end compute cost.
- Run error analysis and identify threats to validity.
- Report negative or inconclusive outcomes.

**Exit:** complete results package with cautious interpretation.

### WP6 — Mentor package (28–31 December)

- Finalize research question, background and gap.
- Summarize dataset, method, baselines and experimental protocol.
- Include tables/plots, limitations, ethics/licence and reproducibility.
- List unresolved choices and the next research phase.
- Prepare a short presentation and mentor-review README.

**Exit:** versioned mentor-review package committed to the repository by 31 December.

## Priority order if time or compute is constrained

1. Literature verification and valid problem framing.
2. Dataset provenance, splits and leakage controls.
3. Embeddings and classical baselines.
4. One minimal quantum/hybrid pilot.
5. Complete reporting and mentor package.

Reduce model count or dataset size transparently before weakening evaluation integrity. Do not skip classical baselines or use the test set for iterative tuning.
