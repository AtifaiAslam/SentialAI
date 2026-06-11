from __future__ import annotations

from dataclasses import asdict, dataclass

from sentinelai.core.config import Settings, get_settings


@dataclass
class AnalyticsSnapshot:
    sentiment_trends: dict[str, int]
    language_trends: dict[str, int]
    emotion_trends: dict[str, int]
    request_volume: int
    model_version: str


class AnalyticsService:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def snapshot(self) -> dict:
        return asdict(
            AnalyticsSnapshot(
                sentiment_trends={"positive": 124, "negative": 42, "neutral": 311},
                language_trends={"en": 280, "es": 50, "fr": 18, "de": 11, "hi": 32, "ar": 7},
                emotion_trends={"joy": 102, "anger": 19, "sadness": 24, "fear": 11, "surprise": 27, "neutral": 294},
                request_volume=538,
                model_version="sentinelai-multilingual-v0",
            )
        )

    def system_status(self) -> dict[str, object]:
        return {
            "status": "operational",
            "environment": self.settings.environment,
            "cache": "redis://configured",
            "database": "postgresql://configured",
            "mlflow": self.settings.mlflow_tracking_uri,
        }
