from __future__ import annotations

from sentinelai.models.aspect_analyzer import AspectSentimentAnalyzer
from sentinelai.models.emotion_model import EmotionModel
from sentinelai.models.explainability import ExplainabilityEngine
from sentinelai.models.language_detector import LanguageDetector
from sentinelai.models.sentiment_model import MultilingualSentimentModel


class MultilingualInferencePipeline:
    def __init__(self) -> None:
        self.language_detector = LanguageDetector()
        self.sentiment_model = MultilingualSentimentModel()
        self.emotion_model = EmotionModel()
        self.aspect_analyzer = AspectSentimentAnalyzer()
        self.explainer = ExplainabilityEngine()
