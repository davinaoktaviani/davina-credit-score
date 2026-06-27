import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Data path - support env variable for cloud deployment
DATA_PATH = os.environ.get(
    "DATA_PATH",
    str(BASE_DIR / "data" / "data_B_clean.csv")
)

TARGET = "Credit_Score"

RANDOM_STATE = 42
TEST_SIZE = 0.2

ARTIFACT_DIR = Path(
    os.environ.get("ARTIFACT_DIR", str(BASE_DIR / "artifacts"))
)

# MLflow - support env variable for AWS remote tracking
MLFLOW_TRACKING_URI = os.environ.get(
    "MLFLOW_TRACKING_URI",
    f"sqlite:///{BASE_DIR}/mlflow.db"
)

MLFLOW_EXPERIMENT = "Credit Score Prediction"
