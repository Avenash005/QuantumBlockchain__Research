# Natural Language Processing

## Topics

- Corpus and label inspection.
- Text normalization and tokenization.
- Stopwords, stemming, lemmatization and their trade-offs.
- N-grams and sparse representations (Bag of Words, TF-IDF).
- Dense word, sentence and document embeddings.
- Supervised text classification and error analysis.

## Research cautions

Start with minimal, justified cleaning. Punctuation, casing, URLs and negation may contain useful signal; do not remove them indiscriminately. Split data before fitting data-dependent transforms. Deduplicate or group related samples where needed to prevent leakage. Keep the same text processing and embeddings for matched classifier comparisons.
