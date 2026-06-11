from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LanguageDetection:
    language: str
    confidence: float


class LanguageDetector:
    def detect(self, text: str, hint: str | None = None) -> LanguageDetection:
        normalized = text.lower()
        if hint:
            return LanguageDetection(language=hint.lower(), confidence=0.98)
        if any(char for char in normalized if "\u0600" <= char <= "\u06ff"):
            return LanguageDetection(language="ar", confidence=0.95)
        if any(token in normalized for token in [" y ", " servicio ", " comida "]):
            return LanguageDetection(language="es", confidence=0.91)
        if any(token in normalized for token in [" et ", " service ", " nourriture "]):
            return LanguageDetection(language="fr", confidence=0.9)
        if any(token in normalized for token in [" und ", " dienst ", " essen "]):
            return LanguageDetection(language="de", confidence=0.9)
        if any(token in normalized for token in ["और", "है", "बहुत"]):
            return LanguageDetection(language="hi", confidence=0.92)
        return LanguageDetection(language="en", confidence=0.99)
