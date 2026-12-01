# Research Workspace

> **Current scope:** LLM-derived text representations + classical, quantum, and hybrid classifiers for a controlled text-classification task.
>
> **Target:** mentor-ready research proposal and reproducible pilot by **31 December 2026**.

This directory is the research execution area. The separate `quantum/` directory remains the learning curriculum. Do not mix tutorial notes with experimental claims.

## Research status

| Workstream | Current status | Exit criterion |
|---|---|---|
| Research question and scope | Drafted | Mentor accepts a testable question |
| Literature review | In progress | Evidence table and gap assessment |
| Dataset selection | Candidate stage | Licence, labels, size and suitability verified |
| Embedding pipeline | Planned | Cached, versioned vectors with provenance |
| Classical baselines | Planned | Reproducible baseline report |
| Quantum/hybrid models | Planned | Feasible circuit/model with resource accounting |
| Comparison and analysis | Planned | Paired evaluation, uncertainty and limitations |
| Proposal | In progress | Complete review package |

## End-to-end workflow

```mermaid
flowchart TD
  A[Research question] --> B[Critical literature review]
  B --> C[Public dataset selection]
  C --> D[Dataset audit and split]
  D --> E[Text cleaning]
  E --> F[LLM embedding generation]
  F --> G[Embedding audit and scaling]
  G --> H[Feature reduction / qubit budget]
  H --> I[Classical baselines]
  H --> J[Quantum / hybrid models]
  I --> K[Matched evaluation]
  J --> K
  K --> L[Error, runtime and resource analysis]
  L --> M[Reproducibility package and mentor review]
```

## Non-negotiable research rules

1. The test set is not used for model selection, feature selection, dimensionality-reduction fitting, threshold selection, or hyperparameter tuning.
2. Fit preprocessing and dimensionality reduction on training data only; apply the fitted transform to validation/test data.
3. Compare models on the same examples and splits. Report macro-F1 for imbalanced multiclass tasks, alongside accuracy and per-class metrics.
4. Cache embeddings with the exact source text hash, model identifier/version, pooling method, dimension, normalization, and generation settings.
5. Report simulator and hardware results separately. A simulator result is not a hardware result.
6. Record end-to-end costs, not only classifier execution: embedding generation, reduction, training, inference, circuit evaluations, shots, and wall-clock time.
7. Report negative findings, unstable runs, resource limitations, and uncertainty. Do not imply quantum advantage without evidence.
8. Preserve dataset licences and terms. Do not commit restricted data, secrets, API keys, or personally identifying data.

## Research documents

- [Problem statement](problem-statement/README.md)
- [Literature review protocol](literature-review/README.md)
- [Text-classification task and dataset audit](text-classification/README.md)
- [Experimental methodology](methodology/README.md)
- [Experiment records and reporting](experiments/README.md)
- [Research questions and hypotheses](research-questions.md)
- [December 2026 execution plan](execution-plan.md)
- [Decision log](decision-log.md)

## Suggested first pilot

Start with a small, balanced, publicly accessible two-class text dataset after checking its licence and provenance. Freeze one embedding model, produce a cached embedding matrix, and establish classical baselines first. Only then select a reduced feature dimension that is experimentally manageable for a small-qubit simulator. The pilot should answer whether the workflow is valid and reproducible, not whether quantum methods win.

## Milestones

- **1–7 December:** literature search protocol, research question refinement, dataset shortlist and licence audit.
- **8–14 December:** dataset inspection, split protocol, preprocessing and embedding pipeline.
- **15–21 December:** classical baselines, feature reduction, pilot quantum/hybrid implementation.
- **22–27 December:** matched experiments, error/resource analysis, repeatability checks.
- **28–31 December:** consolidate evidence, limitations, proposal and mentor-review package.

Adjust dates transparently if access, computation, or literature review changes the scope. Do not compress evidence review merely to preserve a planned result.
