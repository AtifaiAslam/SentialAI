from __future__ import annotations

from dataclasses import dataclass

try:
    from transformers import pipeline
except Exception:  # pragma: no cover - optional dependency
    pipeline = None


@dataclass(frozen=True)
class SentimentPrediction:
    label: str
    score: float


class MultilingualSentimentModel:
    def __init__(self) -> None:
        self._pipeline = None

    def _load(self):
        if self._pipeline is None and pipeline is not None:
            self._pipeline = pipeline(
                task="sentiment-analysis",
                model="cardiffnlp/twitter-xlm-roberta-base-sentiment",
                truncation=True,
            )
        return self._pipeline

    def predict(self, text: str) -> SentimentPrediction:
        model = self._load()
        if model is None:
            lowered = text.lower()
            if any(token in lowered for token in ["amazing", "good", "great", "love"]):
                return SentimentPrediction(label="positive", score=0.91)
            if any(token in lowered for token in ["bad", "terrible", "worst", "hate"]):
                return SentimentPrediction(label="negative", score=0.89)
            return SentimentPrediction(label="neutral", score=0.77)
        result = model(text)[0]
        label = str(result["label"]).lower().replace("label_", "")
        if "pos" in label:
            normalized = "positive"
        elif "neg" in label:
            normalized = "negative"
        else:
            normalized = "neutral"
        return SentimentPrediction(label=normalized, score=float(result["score"]))
