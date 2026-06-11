from __future__ import annotations

from dataclasses import dataclass

try:
    from transformers import pipeline
except Exception:  # pragma: no cover - optional dependency
    pipeline = None


@dataclass(frozen=True)
class EmotionPrediction:
    label: str
    score: float


class EmotionModel:
    def __init__(self) -> None:
        self._pipeline = None

    def _load(self):
        if self._pipeline is None and pipeline is not None:
            self._pipeline = pipeline(
                task="text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                truncation=True,
            )
        return self._pipeline

    def predict(self, text: str) -> EmotionPrediction:
        model = self._load()
        if model is None:
            lowered = text.lower()
            if any(token in lowered for token in ["happy", "delighted", "yay"]):
                return EmotionPrediction(label="joy", score=0.9)
            if any(token in lowered for token in ["angry", "furious", "rage"]):
                return EmotionPrediction(label="anger", score=0.9)
            if any(token in lowered for token in ["sad", "upset", "disappointed"]):
                return EmotionPrediction(label="sadness", score=0.88)
            if any(token in lowered for token in ["afraid", "fear", "scared"]):
                return EmotionPrediction(label="fear", score=0.86)
            if any(token in lowered for token in ["wow", "surprised", "unexpected"]):
                return EmotionPrediction(label="surprise", score=0.84)
            return EmotionPrediction(label="neutral", score=0.8)
        result = model(text)[0]
        return EmotionPrediction(label=str(result["label"]).lower(), score=float(result["score"]))
