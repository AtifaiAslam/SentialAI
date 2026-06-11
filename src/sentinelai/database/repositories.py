from __future__ import annotations

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from sentinelai.database.models import Analytics, ModelVersion, Prediction


class PredictionRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def save(self, prediction: Prediction) -> Prediction:
        self.session.add(prediction)
        self.session.commit()
        self.session.refresh(prediction)
        return prediction

    def trend_counts(self, metric: str) -> list[tuple[str, int]]:
        if metric == "language":
            stmt: Select = select(Prediction.language, func.count()).group_by(Prediction.language)
        elif metric == "emotion":
            stmt = select(Prediction.emotion, func.count()).group_by(Prediction.emotion)
        else:
            stmt = select(Prediction.sentiment, func.count()).group_by(Prediction.sentiment)
        return [(row[0], int(row[1])) for row in self.session.execute(stmt).all()]


class AnalyticsRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def latest_model(self) -> ModelVersion | None:
        stmt = select(ModelVersion).order_by(ModelVersion.created_at.desc())
        return self.session.scalars(stmt).first()

    def request_volume(self) -> int:
        return int(self.session.scalar(select(func.count()).select_from(Prediction)) or 0)

    def recent_predictions(self, limit: int = 50) -> list[Prediction]:
        stmt = select(Prediction).order_by(Prediction.created_at.desc()).limit(limit)
        return list(self.session.scalars(stmt).all())
