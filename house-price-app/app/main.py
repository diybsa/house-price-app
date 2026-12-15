import os
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.schemas import HouseFeatures, Prediction

MODEL_PATH = os.environ.get("MODEL_PATH", "model.joblib")
STATIC_DIR = Path(__file__).parent / "static"
state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"] = joblib.load(MODEL_PATH)
    yield
    state.clear()


app = FastAPI(title="House Price API", version="1.0.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": "model" in state}


@app.post("/predict", response_model=Prediction)
def predict(features: HouseFeatures):
    model = state.get("model")
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    row = np.array([[
        features.med_inc, features.house_age, features.ave_rooms, features.ave_bedrms,
        features.population, features.ave_occup, features.latitude, features.longitude,
    ]])
    value = float(model.predict(row)[0]) * 100000
    return Prediction(predicted_price_usd=round(value, 2), model_name=type(model).__name__)
