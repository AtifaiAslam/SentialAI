from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

from sentinelai.monitoring.metrics import ERROR_COUNT, INFERENCE_LATENCY, REQUEST_COUNT


@dataclass
class ObservabilityEvent:
    endpoint: str
    status: str
    latency_seconds: float


def record_request(endpoint: str, status: str, elapsed_seconds: float) -> None:
    REQUEST_COUNT.labels(endpoint=endpoint, status=status).inc()
    INFERENCE_LATENCY.observe(elapsed_seconds)


def record_error(endpoint: str) -> None:
    ERROR_COUNT.labels(endpoint=endpoint).inc()


def measure(endpoint: str):
    start = perf_counter()

    def finish(status: str) -> ObservabilityEvent:
        elapsed = perf_counter() - start
        record_request(endpoint, status, elapsed)
        return ObservabilityEvent(endpoint=endpoint, status=status, latency_seconds=elapsed)

    return finish
