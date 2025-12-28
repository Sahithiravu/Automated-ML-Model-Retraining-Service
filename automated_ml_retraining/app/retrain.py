import os
import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression

ROOT = os.path.dirname(os.path.dirname(__file__))
TRAIN_DATA = os.path.join(ROOT, "data", "train.csv")
MODEL_PATH = os.path.join(ROOT, "models", "model.pkl")


def train_new_model():
    """Train a new model on `train.csv` and save it to disk."""
    if not os.path.exists(TRAIN_DATA):
        raise FileNotFoundError(f"Training data not found at {TRAIN_DATA}")

    df = pd.read_csv(TRAIN_DATA)
    if "target" not in df.columns:
        raise ValueError("Train CSV must contain a 'target' column")

    X = df.drop("target", axis=1)
    y = df["target"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"✅ Model retrained and saved to {MODEL_PATH}")
    return MODEL_PATH
import os
import pandas as pd
from sklearn.linear_model import LogisticRegression
from .model import save_model

TRAIN_DATA = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "train.csv")

def train_new_model() -> None:
    """Train a new model on training CSV and save it."""
    if not os.path.exists(TRAIN_DATA):
        raise FileNotFoundError(f"Training data not found at {TRAIN_DATA}")

    df = pd.read_csv(TRAIN_DATA)
    X = df.drop("target", axis=1)
    y = df["target"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    save_model(model)
