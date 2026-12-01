# Large Language Models

Study the language technologies that produce useful text representations and support downstream NLP.

## Topics

- Tokenization, vocabulary and context windows.
- Transformer blocks, self-attention and positional information.
- Encoder models, decoder/generative models and encoder-decoder models.
- Sentence-embedding models versus generative chat models.
- Pooling, vector normalization and embedding dimensions.
- Frozen representations versus supervised fine-tuning.
- Evaluation, bias, data contamination, privacy and licensing.

## Research connection

The planned classifier pipeline needs a model designed to produce embeddings. A generative chatbot is not automatically a suitable embedding encoder. Compare candidate embedding models by documented objective, licence, dimensions, language/domain fit, compute needs and reproducibility.

Freeze the chosen model revision for the primary classifier comparison. Cache vectors and record tokenizer, pooling, truncation, normalization, precision and library versions. Do not send sensitive data to hosted services unless terms permit it.
