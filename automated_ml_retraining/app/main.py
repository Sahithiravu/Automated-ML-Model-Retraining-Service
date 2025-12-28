from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

from .model import predict
from .tasks import monitor_model

app = FastAPI(title="Automated ML Retraining Service")


class PredictRequest(BaseModel):
    features: list


@app.get("/")
def home():
    return {"status": "Service running successfully"}


@app.post("/predict")
def make_prediction(req: PredictRequest):
    try:
        df = pd.DataFrame([req.features])
        pred = predict(df)
        return {"prediction": int(pred[0])}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/monitor")
def trigger_monitor():
    monitor_model.delay()
    return {"message": "Monitoring task queued"}
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from .model import predict, load_model
from .tasks import monitor_model

app = FastAPI(title="Automated ML Retraining Service")


class PredictRequest(BaseModel):
    features: list


@app.get("/")
def home():
    return {"status": "Service running successfully"}


@app.post("/predict")
def make_prediction(request: PredictRequest):
    model = load_model()
    if model is None:
        raise HTTPException(status_code=503, detail="Model not available; train or wait for retraining")

    df = pd.DataFrame([request.features])
    try:
        pred = predict(df)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"prediction": int(pred[0])}


@app.get("/monitor")
def trigger_monitor():
    monitor_model.delay()
    return {"message": "Monitoring triggered"}
