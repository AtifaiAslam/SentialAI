from __future__ import annotations

from fastapi import HTTPException, status


def validate_input_text(text: str) -> str:
    normalized = text.strip()
    if not normalized:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Text must not be empty")
    if len(normalized) > 10000:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Text exceeds limit")
    return normalized
