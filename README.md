# Quantum Computing, AI & Large Language Models Research

**Author:** Avenash V  
**Program:** B.Tech — Software Product Engineering  
**Status:** Learning + research in progress  
**Mentor-review target:** 31 December 2026

This repository has two connected but distinct tracks:

1. **Learning track — `quantum/`:** build quantum-computing foundations step by step. Keep this space for explanations, mathematics, worked examples and learning notes.
2. **Research track — `research/`:** investigate text classification using LLM-derived embeddings and compare classical, quantum and hybrid classifiers with reproducible experiments.

## Current research direction

**Working theme:** Evaluating classical, quantum and hybrid classifiers on LLM-derived text embeddings for a public text-classification task.

The planned pipeline is public dataset → audit and split → text preprocessing → fixed LLM/embedding encoder → embedding analysis and dimensionality reduction → classical baselines → quantum/hybrid pilot → matched evaluation.

This is a research question, not a conclusion. We do not assume quantum advantage, improved accuracy, or faster execution. Those claims require evidence from fair experiments.

## Research decisions

| Item | Current decision |
|---|---|
| Domain | Text classification |
| Data | Public datasets; final dataset pending audit |
| Representation | LLM/embedding-model text vectors |
| Implementation | Python and NumPy foundations |
| Comparison | Classical vs quantum vs hybrid |
| Evaluation | Reproducible metrics, runtime and resource reporting |
| Target | Mentor review by 31 December 2026 |

## Repository map

- `quantum/` — learning foundations; currently classical computing through entanglement.
- `ai/` — AI, NLP, LLMs and embeddings.
- `machine-learning/` — classical ML baselines, reduction and evaluation.
- `quantum-machine-learning/` — quantum kernels, feature maps and hybrid methods.
- `datasets/` — public dataset cards, split and artifact conventions.
- `research/` — problem statement, literature review, methodology, experiments and execution plan.
- `examples/` — small runnable demonstrations and notebooks.
- `references/` — source bibliography and paper notes.
- `assets/` — diagrams and experiment plots.
- `notes/` — dated questions and mentor feedback.

## Research workflow

See [research/README.md](research/README.md) for the full protocol and [research/execution-plan.md](research/execution-plan.md) for the December milestones.

## Research integrity

- Verify dataset licences and cite original sources.
- Keep test data isolated from all fitting and model selection.
- Use strong classical baselines and matched splits.
- Record model revisions, seeds, package versions, circuit details and compute costs.
- Distinguish simulator experiments from hardware execution.
- Report failures, uncertainty and limitations.
- Do not claim novelty or quantum advantage before literature and experimental verification.

*This repository is an evolving learning and research record. Planned work is labelled as planned; measured results will only be added after execution.*
