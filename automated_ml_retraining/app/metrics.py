import os
import pandas as pd
from sklearn.metrics import accuracy_score
from .model import load_model

ROOT = os.path.dirname(os.path.dirname(__file__))
TEST_DATA = os.path.join(ROOT, "data", "test.csv")


def evaluate_model():
    """Evaluate the current model on test.csv and return accuracy (float).

    Raises FileNotFoundError if test data or model is missing.
    """
    if not os.path.exists(TEST_DATA):
        raise FileNotFoundError(f"Test data not found at {TEST_DATA}")

    df = pd.read_csv(TEST_DATA)
    if "target" not in df.columns:
        raise ValueError("Test CSV must contain a 'target' column")

    X = df.drop("target", axis=1)
    y = df["target"]

    model = load_model()
    preds = model.predict(X)

    return float(accuracy_score(y, preds))
import os
import pandas as pd
from sklearn.metrics import accuracy_score
from .model import load_model

TEST_DATA = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "test.csv")

def evaluate_model() -> float:
    """Evaluate the current model on test data and return accuracy.

    If model or data are missing, returns 0.0.
    """
    model = load_model()
    if model is None:
        return 0.0

    if not os.path.exists(TEST_DATA):
        return 0.0

    df = pd.read_csv(TEST_DATA)
    X = df.drop("target", axis=1)
    y = df["target"]

    preds = model.predict(X)
    return float(accuracy_score(y, preds))
