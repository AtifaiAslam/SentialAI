from __future__ import annotations

from locust import HttpUser, between, task


class SentinelAIUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def predict(self) -> None:
        self.client.post("/api/v1/predict", json={"text": "The service was excellent."})
