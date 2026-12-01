# Quantum Machine Learning (QML)

QML studies how quantum information processing can be integrated with machine-learning workflows. Keep conceptual learning here; record the actual research protocol and results under `research/`.

## Learning roadmap

1. QML overview and mathematical prerequisites.
2. Classical data encoding and quantum feature maps.
3. Quantum kernels and state fidelity.
4. Quantum-kernel SVM.
5. Quantum KNN and distance estimation.
6. Parameterized quantum circuits and QNNs.
7. Hybrid quantum-classical optimization.
8. Noise, barren plateaus, resource requirements and scaling.
9. Reproducible benchmarking and classical comparisons.

## Method families

- **Quantum kernel methods:** quantum circuits estimate similarities; a classical kernel learner uses the resulting kernel.
- **Variational quantum models:** parameterized circuits are optimized, often with a classical optimizer and quantum measurements.
- **Hybrid workflows:** classical preprocessing/optimization is combined with quantum computation.
- **Classical simulation:** a classical computer simulates a circuit and has its own computational scaling limits.

## Research connection

LLM embeddings are classical vectors. They must be encoded into quantum states. Feature dimension, encoding strategy, qubit count, circuit depth, shots and repeated evaluations constrain feasibility. Dimensionality reduction may be needed; fit it on training data only and report information loss.

A quantum-kernel SVM is a candidate pilot, not a predetermined novelty claim. Compare against credible classical baselines on the same examples and splits.

## Required reporting

Record feature map, circuit diagram, qubit count, depth, entanglement, backend, shots, noise model, number of circuit evaluations, optimizer, runtime and hardware/simulator distinction. Do not infer quantum advantage from simulator accuracy alone.
