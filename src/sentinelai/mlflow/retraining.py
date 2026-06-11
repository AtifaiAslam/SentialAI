from __future__ import annotations

from dataclasses import dataclass

from sentinelai.mlflow.evaluation import evaluate_model


@dataclass(frozen=True)
class RetrainingPlan:
    trigger: str
    action: str


def should_retrain(drift_score: float, threshold: float = 0.15) -> bool:
    return drift_score >= threshold


def build_retraining_plan(predictions: list[str], labels: list[str]) -> RetrainingPlan:
    metrics = evaluate_model(predictions, labels)
    if should_retrain(metrics.drift_score):
        return RetrainingPlan(trigger="drift", action="retrain_and_promote")
    return RetrainingPlan(trigger="monitor", action="retain_current_model")
