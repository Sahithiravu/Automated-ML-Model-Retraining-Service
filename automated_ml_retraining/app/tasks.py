import os
from .celery_worker import celery
from .metrics import evaluate_model
from .retrain import train_new_model

THRESHOLD = float(os.environ.get("MONITOR_THRESHOLD", "0.80"))


@celery.task(name="monitor_model")
def monitor_model():
    try:
        accuracy = evaluate_model()
    except Exception as exc:
        print(f"Error evaluating model: {exc}")
        return {"status": "error", "detail": str(exc)}

    print(f"📊 Model accuracy: {accuracy}")

    if accuracy < THRESHOLD:
        print("⚠️ Accuracy below threshold. Retraining started...")
        retrain_model.delay()

    return {"status": "ok", "accuracy": accuracy}


@celery.task(name="retrain_model")
def retrain_model():
    try:
        path = train_new_model()
    except Exception as exc:
        print(f"Retraining failed: {exc}")
        return {"status": "error", "detail": str(exc)}

    return {"status": "ok", "model_path": path}
from .celery_worker import celery
from .metrics import evaluate_model
from .retrain import train_new_model

THRESHOLD = float(__import__("os").getenv("ACCURACY_THRESHOLD", "0.80"))


@celery.task(name="automated_ml_retraining.app.tasks.monitor_model")
def monitor_model():
    accuracy = evaluate_model()
    print(f"📊 Model accuracy: {accuracy:.4f}")

    if accuracy < THRESHOLD:
        print("⚠️ Accuracy below threshold. Retraining started...")
        retrain_model.delay()
    else:
        print("✅ Accuracy above threshold. No retraining needed.")


@celery.task(name="automated_ml_retraining.app.tasks.retrain_model")
def retrain_model():
    print("🔁 Training new model...")
    train_new_model()
    print("✅ Retraining completed and model saved")
