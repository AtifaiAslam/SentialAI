from __future__ import annotations

from contextlib import contextmanager

import mlflow

from sentinelai.core.config import get_settings


settings = get_settings()
mlflow.set_tracking_uri(settings.mlflow_tracking_uri)


@contextmanager
def run(name: str):
    with mlflow.start_run(run_name=name) as active_run:
        yield active_run
