from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi import Response
from fastapi.responses import PlainTextResponse

from sentinelai.api.deps import get_app_settings
from sentinelai.core.config import Settings
from sentinelai.monitoring.metrics import metrics_registry
from sentinelai.schemas.prediction import (
    BatchPredictionRequest,
    BatchPredictionResponse,
    HealthResponse,
    PredictionRequest,
    PredictionResponse,
)
from sentinelai.services.analytics import AnalyticsService
from sentinelai.services.inference import InferenceService


router = APIRouter()


def get_inference_service(settings: Settings = Depends(get_app_settings)) -> InferenceService:
    return InferenceService(settings=settings)


def get_analytics_service(settings: Settings = Depends(get_app_settings)) -> AnalyticsService:
    return AnalyticsService(settings=settings)


@router.get("/health", response_model=HealthResponse)
def health(settings: Settings = Depends(get_app_settings)) -> HealthResponse:
    return HealthResponse(status="ok", service=settings.app_name, version="0.1.0")


@router.post("/predict", response_model=PredictionResponse)
def predict(
    payload: PredictionRequest,
    service: InferenceService = Depends(get_inference_service),
) -> PredictionResponse:
    return service.predict(payload)


@router.post("/batch-predict", response_model=BatchPredictionResponse)
def batch_predict(
    payload: BatchPredictionRequest,
    service: InferenceService = Depends(get_inference_service),
) -> BatchPredictionResponse:
    if len(payload.items) > service.settings.max_batch_size:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Batch size exceeds configured limit",
        )
    return BatchPredictionResponse(items=[service.predict(item) for item in payload.items])


@router.post("/analyze", response_model=PredictionResponse)
def analyze(
    payload: PredictionRequest,
    service: InferenceService = Depends(get_inference_service),
) -> PredictionResponse:
    return service.predict(payload)


@router.get("/metrics")
def metrics() -> PlainTextResponse:
    return PlainTextResponse(metrics_registry.collect_text(), media_type=metrics_registry.content_type())


@router.get("/analytics")
def analytics(analytics_service: AnalyticsService = Depends(get_analytics_service)) -> dict:
    return analytics_service.snapshot()


@router.get("/languages")
def languages() -> dict[str, list[str]]:
    return {"supported_languages": ["en", "hi", "es", "fr", "de", "ar"]}


@router.get("/model-info")
def model_info(service: InferenceService = Depends(get_inference_service)) -> dict[str, Any]:
    return service.model_info()


@router.get("/system-status")
def system_status(
    analytics_service: AnalyticsService = Depends(get_analytics_service),
) -> dict[str, object]:
    return analytics_service.system_status()
