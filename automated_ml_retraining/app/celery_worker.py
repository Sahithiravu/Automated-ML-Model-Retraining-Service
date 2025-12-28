import os
from celery import Celery

# Read broker URL from environment if provided (useful on Windows/Docker)
BROKER = os.environ.get("CELERY_BROKER_URL", "amqp://guest:guest@localhost:5672//")

celery = Celery(
    "automated_ml_retraining",
    broker=BROKER,
    backend=os.environ.get("CELERY_RESULT_BACKEND", "rpc://"),
)

celery.conf.update(
    timezone=os.environ.get("TZ", "UTC"),
    enable_utc=True,
)
import os
from celery import Celery

# Broker and backend can be overridden with environment variables
BROKER_URL = os.getenv("CELERY_BROKER_URL", "pyamqp://guest@localhost//")
BACKEND_URL = os.getenv("CELERY_RESULT_BACKEND", "rpc://")

celery = Celery("automated_ml_retraining", broker=BROKER_URL, backend=BACKEND_URL)

celery.conf.update(
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
)

# Optional periodic schedule can be set by the user: run monitor every minute by default
celery.conf.beat_schedule = {
    "monitor-every-1-minute": {
        "task": "automated_ml_retraining.app.tasks.monitor_model",
        "schedule": 60.0,
    }
}

# Ensure tasks are imported so they register with Celery
try:
    import automated_ml_retraining.app.tasks  # noqa: F401
except Exception:
    pass
