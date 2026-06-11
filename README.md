# SentinelAI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Production%20API-009688)
![PyTorch](https://img.shields.io/badge/PyTorch-ML%20Stack-ee4c2c)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Storage-316192)
![Redis](https://img.shields.io/badge/Redis-Cache-d82c20)
![MLflow](https://img.shields.io/badge/MLflow-Tracking-0194e2)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088ff)

## Multilingual Sentiment Intelligence Platform

SentinelAI is a production-grade multilingual sentiment intelligence platform for real-time sentiment analysis, emotion detection, aspect-based sentiment analysis, and explainable AI across English, Hindi, Spanish, French, German, and Arabic.

It is designed to feel like a serious 2026-era AI engineering portfolio project: FastAPI backend, PostgreSQL persistence, Redis caching, MLflow experiment tracking, Prometheus metrics, Dockerized deployment, and AWS-ready packaging for ECS, EKS, or Lambda-style container deployments.

## Hero

```mermaid
flowchart LR
  U[Client Apps] --> A[FastAPI Gateway]
  A --> R[Redis Cache]
  A --> P[Prediction Pipeline]
  P --> L[Language Detection]
  P --> S[Sentiment Model]
  P --> E[Emotion Model]
  P --> X[Explainability Engine]
  A --> D[(PostgreSQL)]
  A --> M[MLflow]
  A --> O[Prometheus / Grafana]
```

## Project Overview

SentinelAI turns raw user text into a structured intelligence payload:

- Sentiment: positive, negative, neutral
- Emotions: joy, anger, sadness, fear, surprise, neutral
- Language: English, Hindi, Spanish, French, German, Arabic
- Aspect-based sentiment: food, service, pricing, and fallback overall sentiment
- Explainability: confidence, keywords, and attention-style rationale
- Analytics: sentiment, language, emotion, and API usage trends

## Key Features

- Multilingual inference with XLM-RoBERTa-compatible architecture
- Aspect-based sentiment analysis for entity-level insights
- Explainable responses with keyword and attention-style attribution
- Redis-backed caching for sub-50ms cached response targets
- PostgreSQL persistence for predictions, feedback, analytics, and model versions
- MLflow experiment tracking and model registry workflow
- Prometheus metrics endpoint for observability pipelines
- Docker Compose local stack with API, Postgres, Redis, and MLflow
- CI pipeline ready for linting, tests, and coverage gates
- Security primitives for JWT, API keys, input validation, and rate limiting

## Architecture

```mermaid
flowchart TB
  Client -->|POST /predict| FastAPI
  FastAPI --> RateLimit[Rate Limiter]
  FastAPI --> Auth[JWT / API Key]
  FastAPI --> Cache[Redis]
  FastAPI --> Service[Inference Service]
  Service --> Lang[Language Detector]
  Service --> Sent[Sentiment Model]
  Service --> Emo[Emotion Model]
  Service --> Asp[Aspect Analyzer]
  Service --> Expl[Explainability Engine]
  FastAPI --> DB[(PostgreSQL)]
  Service --> MLflow[MLflow Tracking]
  FastAPI --> Metrics[Prometheus Metrics]
  Metrics --> Grafana[Grafana Dashboards]
```

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| API | FastAPI, Uvicorn | High-performance HTTP API |
| ML | Transformers, PyTorch, SentenceTransformers | Multilingual inference stack |
| Storage | PostgreSQL | Persistent prediction and analytics records |
| Cache | Redis | Low-latency response caching |
| Tracking | MLflow | Experiments, registry, and versioning |
| Monitoring | Prometheus, Grafana | Metrics and dashboards |
| Testing | PyTest, Locust | Unit, API, and load testing |
| Deployment | Docker, Docker Compose | Reproducible local and container builds |
| CI/CD | GitHub Actions | Automated validation |

## Installation

```bash
git clone <your-repo-url>
cd SentinelAI
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

Open:

- API docs: http://localhost:8000/docs
- OpenAPI schema: http://localhost:8000/api/v1/openapi.json

## Docker Setup

```bash
docker compose up --build
```

Services:

- API: http://localhost:8000
- PostgreSQL: localhost:5432
- Redis: localhost:6379
- MLflow: http://localhost:5000

## API Examples

### `POST /api/v1/predict`

```bash
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"The food was amazing but the service was terrible."}'
```

Response:

```json
{
  "text": "The food was amazing but the service was terrible.",
  "language": "en",
  "sentiment": "neutral",
  "sentiment_confidence": 0.81,
  "emotion": "neutral",
  "emotion_confidence": 0.77,
  "aspects": {"food": "neutral", "service": "neutral"},
  "keywords": ["food", "amazing", "service", "terrible"],
  "explanations": {
    "important_keywords": ["food", "amazing", "service", "terrible"],
    "attention_map": {"food": 1.0, "amazing": 0.9, "service": 0.8, "terrible": 0.7}
  },
  "model_version": "sentinelai-multilingual-v0",
  "cached": false
}
```

### Batch prediction

```bash
curl -X POST http://localhost:8000/api/v1/batch-predict \
  -H "Content-Type: application/json" \
  -d '{"items":[{"text":"Great product"},{"text":"Service was awful"}]}'
```

### Analytics

```bash
curl http://localhost:8000/api/v1/analytics
```

### Model info

```bash
curl http://localhost:8000/api/v1/model-info
```

## Screenshots

Add UI or dashboard screenshots here before publishing the repo:

- [HTML dashboard](dashboards/sentinelai-dashboard.html)
- [Screenshot placeholder](screenshots/README.md)
- API docs screenshot
- Grafana dashboard screenshot
- MLflow experiment dashboard screenshot

## Monitoring

SentinelAI exposes Prometheus-formatted metrics at `GET /api/v1/metrics` and is structured for Grafana dashboards covering:

- Request volume
- Latency percentiles
- Error rate
- Cache hit rate
- Model version distribution
- Language and sentiment trends

## MLOps

- MLflow tracking URI is configurable through `MLFLOW_TRACKING_URI`
- Model version metadata is stored in PostgreSQL
- Retraining triggers are designed around drift scores and feedback signals
- Evaluation pipeline can be extended with gold labels and benchmark datasets
- Model registry workflow supports promotion by stage and artifact URI

## Performance Benchmarks

Target operating profile:

- 5M+ requests/day
- Under 50ms for cached responses
- Under 150ms inference latency for warm paths
- Horizontally scalable behind a load balancer
- Asynchronous processing for batch workloads and retraining jobs

Current repo implementation includes the architecture and testing scaffolding for those targets; production throughput depends on model hosting, autoscaling, and infra tuning.

## Why This Project Matters

This is not a toy classifier. It demonstrates the ability to design an AI system that combines multilingual NLP, explainability, persistence, observability, and deployment discipline into a product-shaped service that can be discussed in interviews and portfolio reviews.

## Resume-Ready Impact

See [resume bullets](docs/resume-bullets.md) for quantified bullet examples you can adapt to a CV or LinkedIn profile.

## Roadmap

- Add fine-tuned XLM-RoBERTa checkpoints for each supported language family
- Expand aspect extraction with dependency parsing and LLM-assisted weak supervision
- Add active learning and human feedback loops
- Add async queueing for high-volume batch inference
- Add A/B model routing and canary deployments
- Add full Grafana dashboards and alert rules

## Contributing

See [contributing guide](docs/contributing.md).

## Troubleshooting

See [troubleshooting guide](docs/troubleshooting.md).

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

See [LICENSE](LICENSE).

## Contact

Maintained as a portfolio-grade AI engineering project. Replace this section with your email, portfolio, or GitHub profile before publishing.

## LinkedIn

See [LinkedIn launch post](docs/linkedin-launch-post.md) for a high-engagement announcement draft.
