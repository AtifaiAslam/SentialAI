from __future__ import annotations

import sys
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sentinelai.mlflow.retraining import build_retraining_plan


if __name__ == "__main__":
    plan = build_retraining_plan(["positive", "negative"], ["positive", "negative"])
    print(plan)
