# Literature Review Protocol

## Purpose

Establish what has already been done, identify a defensible gap, and decide whether the planned experiment is worthwhile. The repository's working research direction is provisional until this review is completed.

## Search themes

1. LLM/sentence embeddings for supervised text classification.
2. Classical classifiers on dense text embeddings.
3. Quantum kernels and quantum feature maps for classification.
4. Quantum and hybrid text/NLP classification.
5. Classical data encoding into quantum circuits and dimensionality reduction.
6. Benchmarking, resource estimation, noise, generalization, and reproducibility in QML.

## Search sources

Prioritize peer-reviewed venues and primary sources: IEEE Xplore, ACM Digital Library, ACL Anthology, arXiv (clearly mark preprints), Semantic Scholar/Crossref for discovery, publisher pages, and official framework documentation for implementation facts. Follow references and citing papers from relevant studies.

## Search-log template

| Date | Source/database | Exact query | Filters | Hits screened | Relevant papers |
|---|---|---|---|---:|---:|
| YYYY-MM-DD |  |  |  |  |  |

Save exact search strings and date. Define a publication window only when justified; include seminal older work where necessary.

## Inclusion criteria

- Directly relevant to text classification, embedding-based classification, quantum kernels/QML, or the methods needed to connect them.
- Method and evaluation are described well enough to assess.
- Dataset, metrics, and limitations can be extracted.
- Peer-reviewed papers preferred; high-quality preprints may be included with their status clearly labelled.

## Exclusion criteria

- Unsupported marketing claims or papers without enough methodological detail.
- Work unrelated to the research question after title/abstract screening.
- Duplicate versions (retain the most authoritative version and note preprint history).
- Claims that cannot be checked in the source.

## Paper extraction matrix

| Field | Record |
|---|---|
| Citation | Authors, title, venue, year, DOI/URL |
| Publication status | Peer reviewed / preprint / technical report |
| Research question | What did the authors investigate? |
| Dataset | Name, domain, size, labels, licence if stated |
| Representation | TF-IDF, static embeddings, transformer/LLM embeddings, other |
| Model | Classical, quantum kernel, QNN, hybrid |
| Quantum details | Encoding, feature map, qubits, depth, shots, backend |
| Protocol | Splits, tuning, seeds, leakage controls |
| Metrics | Accuracy, F1, runtime, resource counts |
| Findings | Report authors' results accurately |
| Limitations | Stated limitations and your critique |
| Relevance | How it informs this study |
| Verification | DOI and publisher/source checked? |

## Synthesis questions

- Which text domains and datasets have already been tested?
- Are papers using comparable embeddings, representations, baselines, and splits?
- Are comparisons fair in tuning budget and resource accounting?
- Are reported gains robust across seeds/datasets, or limited to a narrow setup?
- What are the encoding bottlenecks and qubit/shot costs?
- Is there a specific, evidence-backed gap that is feasible within this project?

## Current seed reference

Devadas, R. M., & T, S. (2025). *Quantum machine learning: A comprehensive review of integrating AI with quantum computing for computational advancements*. MethodsX, 14, 103318. https://doi.org/10.1016/j.mex.2025.103318

Treat this as a survey starting point. Verify its bibliographic metadata and inspect primary studies before citing specific performance claims.

## Exit criterion

A literature-review section is not complete until the search process is recorded, relevant studies are extracted, contradictory evidence is discussed, and a specific research gap (or a decision to revise the question) is supported by citations.
