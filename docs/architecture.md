# SentinelAI Architecture

```mermaid
flowchart LR
  Client --> API[FastAPI]
  API --> Cache[Redis]
  API --> DB[(PostgreSQL)]
  API --> ML[Inference Pipeline]
  ML --> XLMR[XLM-RoBERTa]
  ML --> ST[SentenceTransformers]
  API --> MLF[MLflow]
  API --> Metrics[Prometheus]
  Metrics --> Grafana[Grafana]
```
