# Research Code

The starter code is intentionally modular and does not contain a fixed dataset, model choice or quantum algorithm.

## Current utilities

- `data/inspect_dataset.py`: inspect a CSV's missing values, duplicates, label counts and text lengths.
- `features/reduce_embeddings.py`: fit scaling and PCA on training embeddings only; transform validation/test using the fitted objects.
- `evaluation/classification_metrics.py`: calculate standard classification metrics from saved label arrays.

## Environment

Create a virtual environment and install `requirements-research.txt`. After the first successful setup, record exact package versions in a lock file and include OS/Python/hardware details in each experiment manifest.

## Important

These utilities are scaffolding, not completed experiments. Validate paths, row alignment, split manifests and data licences before running. Never tune on the final test partition.
