from typing import Dict, List

from pydantic import BaseModel, ConfigDict, Field


class CustomerRFMRequest(BaseModel):
    recency_days: int = Field(
        ...,
        ge=0,
        le=3650,
        description="Hari sejak transaksi terakhir (>= 0)",
    )
    frequency: int = Field(
        ...,
        ge=1,
        le=10000,
        description="Jumlah faktur transaksi unik (>= 1)",
    )
    monetary_idr: float = Field(
        ...,
        gt=0,
        le=1_000_000_000,
        description="Total nilai belanja kumulatif dalam IDR (> 0)",
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "recency_days": 14,
                "frequency": 8,
                "monetary_idr": 1850000,
            }
        }
    )


class PredictionResponse(BaseModel):
    cluster_id: int
    segment_name: str
    description: str
    recommended_action: str
    input_features: CustomerRFMRequest
    distance_to_centroid: float
    all_cluster_distances: Dict[str, float]
    model_version: str


class BatchPredictRequest(BaseModel):
    customers: List[CustomerRFMRequest] = Field(..., min_length=1, max_length=500)


class BatchPredictResponse(BaseModel):
    count: int
    predictions: List[PredictionResponse]
