from __future__ import annotations


class ExplainabilityEngine:
    def keywords(self, text: str) -> list[str]:
        stopwords = {"the", "and", "is", "was", "were", "a", "an", "to", "of", "in", "for", "it", "this", "that"}
        tokens = [token.strip(".,!?;:\"'()[]{}").lower() for token in text.split()]
        seen: list[str] = []
        for token in tokens:
            if token and token not in stopwords and token not in seen:
                seen.append(token)
        return seen[:12]

    def attention(self, keywords: list[str]) -> dict[str, float]:
        return {keyword: round(max(0.1, 1.0 - index * 0.12), 3) for index, keyword in enumerate(keywords[:8])}
