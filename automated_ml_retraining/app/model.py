import os
import joblib

ROOT = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(ROOT, "models", "model.pkl")


def load_model():
    """Load the trained model from disk.

    Raises FileNotFoundError if the model does not exist.
    """
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}. Train a model first.")
    return joblib.load(MODEL_PATH)


def predict(X):
    model = load_model()
    return model.predict(X)
import os
import joblib
from typing import Optional

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "model.pkl")

def load_model() -> Optional[object]:
    """Load and return the saved model. Returns None if model not found."""
    if not os.path.exists(MODEL_PATH):
        return None
    return joblib.load(MODEL_PATH)

def save_model(model: object):
    """Persist model to disk, ensuring directory exists."""
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

def predict(X):
    """Predict using the current model. Raises ValueError if model missing."""
    model = load_model()
    if model is None:
        raise ValueError("Model not found. Train a model first.")
    return model.predict(X)
