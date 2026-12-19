# E-commerce Recommendation System

Multi-stage recommender (retrieve, rank, re-rank) on Amazon Reviews 2023.

Stack: Kafka, SeaweedFS, PySpark, Redis, TensorFlow/Keras, LightGBM, MLflow.

## Quick start

```bash
cp .env.example .env
uv sync
make up
make verify
bash scripts/download_data.sh
```

Run the tests and the style check:

```bash
make test
make lint
```
