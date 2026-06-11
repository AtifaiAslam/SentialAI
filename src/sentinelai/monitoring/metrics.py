from __future__ import annotations

from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST


REQUEST_COUNT = Counter("sentinelai_requests_total", "Total API requests", ["endpoint", "status"])
INFERENCE_LATENCY = Histogram("sentinelai_inference_latency_seconds", "Inference latency")
ERROR_COUNT = Counter("sentinelai_errors_total", "Total API errors", ["endpoint"])


class MetricsRegistry:
    @staticmethod
    def collect_text() -> str:
        return generate_latest().decode("utf-8")

    @staticmethod
    def content_type() -> str:
        return CONTENT_TYPE_LATEST


metrics_registry = MetricsRegistry()
