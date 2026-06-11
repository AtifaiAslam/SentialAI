from __future__ import annotations


class AspectSentimentAnalyzer:
    def analyze(self, text: str) -> dict[str, str]:
        lowered = text.lower()
        results: dict[str, str] = {}
        if any(token in lowered for token in ["food", "meal", "dish", "taste"]):
            results["food"] = self._sentiment(lowered)
        if any(token in lowered for token in ["service", "staff", "support"]):
            results["service"] = self._sentiment(lowered)
        if any(token in lowered for token in ["price", "cost", "expensive", "cheap"]):
            results["pricing"] = self._sentiment(lowered)
        return results or {"overall": self._sentiment(lowered)}

    def _sentiment(self, text: str) -> str:
        positive = sum(token in text for token in ["amazing", "good", "great", "excellent", "love"])
        negative = sum(token in text for token in ["bad", "terrible", "worst", "hate", "awful"])
        if positive > negative:
            return "positive"
        if negative > positive:
            return "negative"
        return "neutral"
