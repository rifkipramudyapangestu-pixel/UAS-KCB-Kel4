from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from api.predictor import SegmentationPredictor
from api.schemas import (
    BatchPredictRequest,
    BatchPredictResponse,
    CustomerRFMRequest,
    PredictionResponse,
)

predictor: SegmentationPredictor | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global predictor
    predictor = SegmentationPredictor()
    yield


app = FastAPI(
    title="UMKM XYZ Print — Customer Segmentation RFM API",
    description="REST API Segmentasi Pelanggan UMKM Percetakan Digital berbasis RFM Clustering (UAS KCB Kelompok 4).",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["System"])
def health_check():
    return {"status": "healthy", "model_loaded": predictor is not None}


@app.get("/model-info", tags=["System"])
def model_info():
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model belum dimuat")
    return predictor.metadata


@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
def predict_single(payload: CustomerRFMRequest):
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model belum dimuat")
    return predictor.predict_one(payload)


@app.post("/predict/batch", response_model=BatchPredictResponse, tags=["Prediction"])
def predict_batch(payload: BatchPredictRequest):
    if predictor is None:
        raise HTTPException(status_code=503, detail="Model belum dimuat")
    results = [predictor.predict_one(item) for item in payload.customers]
    return BatchPredictResponse(count=len(results), predictions=results)
