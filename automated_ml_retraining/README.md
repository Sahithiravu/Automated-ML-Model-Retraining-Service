# Automated ML Retraining Service

This repository contains a minimal FastAPI + Celery service that monitors model performance and retrains when accuracy falls below a threshold.

Quick run (Windows):

1. Install Python deps:

```powershell
python -m pip install -r automated_ml_retraining/requirements.txt
```

2. Install and start RabbitMQ (Windows):
- Install Erlang + RabbitMQ using official installers.
- Start the RabbitMQ service (Services app) or via `rabbitmq-server.bat`.

3. Ensure `automated_ml_retraining/data/train.csv` and `test.csv` exist (sample prep scripts can generate them).

4. Start a Celery worker (from project root):

```powershell
celery -A automated_ml_retraining.app.celery_worker.celery worker --loglevel=info
```

5. Start the FastAPI app:

```powershell
uvicorn automated_ml_retraining.app.main:app --reload
```

6. Trigger monitoring:

Visit `http://127.0.0.1:8000/monitor` or `POST /predict` with JSON `{ "features": [f1, f2, ...] }`.

Notes:
- Broker URL can be overridden with `CELERY_BROKER_URL` env var.
- Set `MONITOR_THRESHOLD` env var to change the accuracy threshold.
