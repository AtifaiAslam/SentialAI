from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RegisteredModel:
    name: str
    version: str
    stage: str
    artifact_uri: str


class ModelRegistryService:
    def latest(self) -> RegisteredModel:
        return RegisteredModel(
            name="sentinelai-multilingual",
            version="v0.1.0",
            stage="production",
            artifact_uri="s3://sentinelai-models/multilingual/v0.1.0",
        )
