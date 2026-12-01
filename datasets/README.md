# Public Dataset Management

This repository uses public text datasets for research. Public availability does not automatically mean unrestricted redistribution or every form of reuse is permitted.

## Rules

- Check the original publisher's licence and terms before downloading or processing.
- Cite the dataset paper/source and record dataset version and download date.
- Do not commit raw data unless the licence explicitly permits redistribution and the repository's storage policy allows it.
- Prefer reproducible download instructions or official dataset loaders.
- Keep secrets, personal data, restricted material, and large generated artifacts out of Git.
- Store preprocessing scripts and manifests, not duplicate copies of source corpora.

## Directory convention

```text
datasets/
├── README.md
├── manifests/
│   └── dataset-card-template.yaml
├── splits/
│   └── README.md
├── processed/
│   └── README.md
└── embeddings/
    └── README.md
```

Generated data and embeddings may be large or derived from licensed text. Keep them local or in approved artifact storage unless reuse and redistribution terms are clear.

## Initial dataset shortlist

Investigate IMDb, AG News, DBPedia, SST-2 and 20 Newsgroups as possible benchmarks. This is a discovery list only. Final choice must follow source-level licence/provenance checks, label inspection, leakage review, and literature review.

## Dataset card

Copy `manifests/dataset-card-template.yaml` for each chosen dataset. Record the source, citation, licence, version, fields, labels, counts, class balance, data quality, split method and known limitations.
