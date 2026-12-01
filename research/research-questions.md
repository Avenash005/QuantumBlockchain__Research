# Research Questions and Hypotheses

These are provisional and must be checked against the literature before finalization.

## Primary question

Under a controlled text-classification protocol using fixed LLM-derived embeddings, how do selected classical classifiers compare with quantum or hybrid classifiers in predictive performance, stability and computational cost?

## Secondary questions

- How does feature-reduction dimension affect classification and feasible qubit requirements?
- How sensitive are quantum/hybrid results to encoding, circuit depth, shots, backend and random seed?
- Do differences persist across repeated seeds or splits?
- What costs arise from embedding, reduction, data encoding and circuit evaluation?

## Hypotheses to test, not assume

- **H0:** The selected quantum/hybrid model does not outperform the selected classical reference on the pre-defined primary metric under this protocol.
- **H1:** The selected quantum/hybrid model differs from the classical reference on the primary metric.

Use a two-sided comparison unless a directional hypothesis is justified before examining test results. Define the primary metric and model-selection rule in advance. Report effect sizes and uncertainty, not only p-values.

## Variables

| Type | Examples |
|---|---|
| Independent | Classifier, reduced dimension, encoding, depth, shots |
| Dependent | Macro-F1, accuracy, per-class metrics, runtime, resource counts |
| Controlled | Dataset, split indices, embeddings, preprocessing, environment |
| Confounders | Class imbalance, leakage, stochastic optimization, simulator precision |

A result on one small dataset cannot establish general superiority.
