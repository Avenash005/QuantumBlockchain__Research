# Text Classification and Dataset Protocol

## Task definition

The initial task is supervised text classification using a public dataset. Final domain, label set, and dataset are **not locked** until dataset inspection and literature review are complete.

## Dataset selection checklist

- [ ] Publicly accessible source and stable dataset identifier.
- [ ] Licence/terms permit the intended research and processing.
- [ ] Clear citation and version/date.
- [ ] Text field and target label are documented.
- [ ] Enough examples per class for stratified splitting.
- [ ] No obvious duplicate or near-duplicate leakage across splits.
- [ ] Language and domain match the research question.
- [ ] Data is manageable for local preprocessing and embeddings.
- [ ] Sensitive/personal fields are absent or handled appropriately.
- [ ] Label noise and class imbalance have been measured.

## Candidate discovery list

These are candidates to investigate, not approved choices. Verify current access, terms, versions, label definitions, and suitability from the original source before adoption.

| Candidate | Task | Why consider it | Checks before use |
|---|---|---|---|
| IMDb Large Movie Review Dataset | Binary sentiment | Common, understandable benchmark | Licence, split conventions, duplicates |
| AG News | Topic classification | Four topic classes and manageable pilot | Source terms, class balance, text fields |
| DBPedia ontology classification | Topic/entity categories | Multi-class classification | Label mapping, size, source/licence |
| SST-2 | Binary sentiment | Short-text sentiment benchmark | Dataset version, source terms, split labels |
| 20 Newsgroups | Topic classification | Classic text benchmark | Historical data, headers/metadata leakage, licence |

Choose one primary dataset and optionally one external validation dataset. Do not cherry-pick after seeing test outcomes.

## Dataset audit

Record:
- Dataset name, publisher, citation, canonical URL, version and download date.
- Licence and allowed use; store a copy/link to licence terms in the research record.
- Total samples, unique samples, missing text/labels, duplicates.
- Class counts and imbalance ratio.
- Text-length distribution (characters and tokens if available).
- Language, domain, label definitions, and known collection artefacts.
- Data filtering and exclusions, with counts and reasons.

## Leakage-resistant split

1. Preserve an official split where it is defensible; otherwise create a stratified train/validation/test split with a fixed seed.
2. Keep exact example IDs/indices in versioned split files; do not commit raw restricted text.
3. Deduplicate before splitting when permitted, and document the method. Group related examples by source/user/thread when this is needed to avoid group leakage.
4. Fit imputation, scaling, feature selection, and dimensionality reduction on training data only.
5. Keep the test set untouched until the protocol and tuning are frozen.
6. If multiple seeds are used, state whether they change the split or only model initialization.

## Text cleaning

Start with minimal, justified cleaning. Avoid removing punctuation, negation, casing, URLs, or stopwords automatically: these can contain task signal. Apply exactly the same text normalization to all compared models where applicable. Preserve a raw-text reference and document each transformation.

## Embedding generation record

Record model identifier and immutable revision where available, library/runtime version, tokenizer, pooling method, maximum sequence length, truncation/padding, normalization, precision, batch size, device, and date. Store vectors as versioned artifacts and associate each row with an example ID and text hash. Never fit classifier or reduction transforms before splitting.

## Dataset card template

Copy this into a dataset-specific page:

```yaml
dataset_name:
source_url:
citation:
version:
download_date:
licence:
task:
language:
text_column:
label_column:
labels:
sample_count:
class_counts:
missing_values:
duplicate_policy:
split_strategy:
random_seed:
preprocessing:
known_biases_or_limitations:
```
