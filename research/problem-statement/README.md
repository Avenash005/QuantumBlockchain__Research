# Problem Statement

## Working title

**Evaluating Classical, Quantum, and Hybrid Classifiers on LLM-Derived Text Embeddings**

This is a working title, not a claim of novelty. It must be revised after the literature review.

## Context

Text-classification systems commonly transform text into numerical representations and then use a classifier to predict labels. LLM-derived embeddings provide dense semantic representations. Quantum machine-learning proposals introduce quantum feature maps, kernels, or parameterized circuits into parts of the learning pipeline. However, practical usefulness depends on the dataset, representation, encoding method, circuit resources, evaluation protocol, and comparison baseline.

## Problem

It is not yet established for the selected task whether a quantum or hybrid classifier applied to a controlled, reduced-dimensional representation of LLM text embeddings provides a measurable benefit over credible classical classifiers under comparable data and evaluation conditions.

## Aim

Design and evaluate a reproducible experimental pipeline that compares classical and quantum/hybrid classification approaches using public text data and documented LLM-based embeddings.

## Objectives

1. Review primary literature on LLM embeddings for text classification and quantum/hybrid classification.
2. Select a public text dataset with clear provenance, labels, and permitted research use.
3. Define a leakage-resistant train/validation/test protocol.
4. Generate and cache embeddings using a documented fixed embedding model.
5. Establish classical baselines on the same representations.
6. Evaluate at least one well-motivated quantum or hybrid approach at a feasible feature/qubit scale.
7. Compare predictive quality, stability, computational cost, and limitations.
8. Publish a reproducibility record sufficient for another student to rerun the pipeline.

## Scope

**Included:** English-language public text dataset for the initial pilot (unless the literature and mentor review justify another language); supervised classification; fixed embedding model; classical baselines; simulator-based quantum/hybrid experiments; Python/NumPy-based data analysis.

**Not assumed:** quantum advantage, better accuracy, faster runtime, or a novel algorithm.

**Out of scope for the initial pilot:** training an LLM from scratch, large-scale quantum hardware claims, clinical/legal decisions, private datasets, and broad claims across all languages or domains.

## Definitions

- **Embedding:** a numerical vector representing text, produced by a specified encoder.
- **Classical baseline:** a conventional model such as logistic regression, linear SVM, RBF SVM, or a simple neural network.
- **Quantum kernel:** a similarity function estimated through quantum-state overlaps or an equivalent circuit construction.
- **Hybrid classifier:** a model combining classical data processing/optimization with a quantum circuit or kernel component.
- **Quantum simulator:** software that classically simulates quantum circuits; it does not demonstrate hardware speedup.

## Expected contribution

The defensible expected contribution is an empirical, reproducible comparison and an analysis of the conditions and constraints under which the evaluated approaches work. A stronger novelty claim may only be made after a systematic literature review confirms a specific gap.

## Approval questions for mentor

- Is the research question sufficiently narrow?
- Which dataset/domain is most defensible?
- Is a quantum-kernel SVM an appropriate first quantum baseline?
- Which number of features/qubits and shot budget are feasible?
- What level of novelty is expected for the proposed academic work?
