"""Entrypoint REST API FastAPI — Segmentasi Pelanggan UMKM XYZ Print (Kelompok 4)."""

from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException

from api.predictor import SegmentationPredictor
from api.schemas import (
    BatchPredictRequest,
    BatchPredictResponse,
    CustomerRFMRequest,
    PredictionResponse,
)

predictor: Optional[SegmentationPredictor] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Memuat model dan metadata sekali saat server startup (NFR Performa)."""
    global predictor
    predictor = SegmentationPredictor()
    yield
    predictor = None


app = FastAPI(
    title="UMKM XYZ Print — Customer Segmentation RFM API",
    description=(
        "REST API Segmentasi Pelanggan UMKM Percetakan Digital (*XYZ Print*) "
        "berbasis RFM Clustering (K-Means + Selective log1p + StandardScaler). "
        "Project UAS Kecerdasan Buatan — Kelompok 4."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


def _get_predictor() -> SegmentationPredictor:
    if predictor is None:
        raise HTTPException(
            status_code=503, detail="Model segmentasi belum dimuat oleh server."
        )
    return predictor


@app.get("/health", tags=["System"])
def health_check():
    """Cek status layanan API dan kesiapan model terlatih."""
    return {
        "status": "healthy" if predictor is not None else "unavailable",
        "model_loaded": predictor is not None,
    }


@app.get("/model-info", tags=["System"])
def model_info():
    """Mengembalikan metadata model, fitur, metrik evaluasi, dan daftar segmen."""
    active_predictor = _get_predictor()
    return active_predictor.metadata


@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
def predict_single(payload: CustomerRFMRequest):
    """Memprediksi segmen 1 pelanggan baru berdasarkan nilai Recency, Frequency, dan Monetary."""
    active_predictor = _get_predictor()
    return active_predictor.predict_one(payload)


@app.post("/predict/batch", response_model=BatchPredictResponse, tags=["Prediction"])
def predict_batch(payload: BatchPredictRequest):
    """Memprediksi segmen banyak pelanggan sekaligus (1–500 item per request)."""
    active_predictor = _get_predictor()
    results = [active_predictor.predict_one(item) for item in payload.customers]
    return BatchPredictResponse(count=len(results), predictions=results)
