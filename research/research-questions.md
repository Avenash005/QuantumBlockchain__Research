# Research Questions and Hypotheses

These are provisional and must be checked against the literature before finalization.

## Primary research question

**RQ1.** Under a controlled text-classification protocol using fixed LLM-derived embeddings, how do selected classical classifiers compare with quantum or hybrid classifiers in predictive performance, stability, and computational cost?

## Secondary questions

- **RQ2.** How does the feature-reduction dimension (and therefore the feasible qubit count for a chosen encoding) affect classification performance and quantum resource requirements?
- **RQ3.** How sensitive are quantum/hybrid results to encoding choice, circuit depth, shots, simulator settings, and random seed?
- **RQ4.** Do any observed differences remain meaningful across repeated stratified splits or seeds, rather than appearing in one run?
- **RQ5.** What practical limitations arise from embedding generation, dimensionality reduction, quantum data encoding, circuit evaluation, and scaling?

## Hypotheses to test, not assume

- **H0:** The evaluated quantum/hybrid model does not outperform the selected classical reference model on the pre-registered primary metric under the defined protocol.
- **H1:** The evaluated quantum/hybrid model differs from the selected classical reference model on the primary metric under the defined protocol.

Use a two-sided comparison unless a directional hypothesis is justified before examining test results. Define the primary metric and comparison model before final evaluation. Report effect size and uncertainty, not only a p-value.

## Variables

| Type | Examples |
|---|---|
| Independent | Classifier family, reduced feature dimension, encoding, circuit depth, shots |
| Dependent | Macro-F1 (primary candidate), accuracy, precision, recall, balanced accuracy, runtime, resource counts |
| Controlled | Dataset version, split indices, embeddings, preprocessing, hardware/software environment |
| Potential confounders | Class imbalance, leakage, stochastic optimization, simulator precision, unequal tuning effort |

## Decision gate

Do not present H1 as supported until repeated, matched experiments and uncertainty analysis support it. A result on one small dataset cannot establish general superiority.
