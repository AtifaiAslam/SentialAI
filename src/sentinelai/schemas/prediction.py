from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


SentimentLabel = Literal["positive", "negative", "neutral"]
EmotionLabel = Literal["joy", "anger", "sadness", "fear", "surprise", "neutral"]


class PredictionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=10000)
    language_hint: str | None = Field(default=None, max_length=16)
    include_explanations: bool = True


class BatchPredictionRequest(BaseModel):
    items: list[PredictionRequest]


class PredictionResponse(BaseModel):
    text: str
    language: str
    sentiment: SentimentLabel
    sentiment_confidence: float
    emotion: EmotionLabel
    emotion_confidence: float
    aspects: dict[str, SentimentLabel]
    keywords: list[str]
    explanations: dict[str, Any]
    model_version: str
    cached: bool = False


class BatchPredictionResponse(BaseModel):
    items: list[PredictionResponse]


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
