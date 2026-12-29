"""Skema validasi input/output Pydantic untuk REST API Segmentasi Pelanggan RFM."""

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
        description="Jumlah total faktur transaksi unik (>= 1)",
    )
    monetary_idr: float = Field(
        ...,
        gt=0,
        le=1_000_000_000,
        description="Total nilai belanja kumulatif dalam Rupiah/IDR (> 0)",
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
    cluster_id: int = Field(..., description="ID klaster hasil prediksi model")
    segment_name: str = Field(..., description="Nama segmen bisnis pelanggan")
    description: str = Field(..., description="Deskripsi karakteristik segmen")
    recommended_action: str = Field(
        ..., description="Rekomendasi strategi promosi/retensi UMKM"
    )
    input_features: CustomerRFMRequest = Field(
        ..., description="Fitur RFM pelanggan yang dikirim"
    )
    distance_to_centroid: float = Field(
        ..., description="Jarak Euclidean ke centroid klaster terpilih (ruang terstandar)"
    )
    all_cluster_distances: Dict[str, float] = Field(
        ..., description="Jarak Euclidean ke seluruh centroid klaster"
    )
    model_version: str = Field(..., description="Versi model dari model_metadata.json")


class BatchPredictRequest(BaseModel):
    customers: List[CustomerRFMRequest] = Field(
        ...,
        min_length=1,
        max_length=500,
        description="Daftar pelanggan yang akan diprediksi (1–500 item)",
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "customers": [
                    {"recency_days": 14, "frequency": 8, "monetary_idr": 1850000},
                    {"recency_days": 95, "frequency": 3, "monetary_idr": 300000},
                    {"recency_days": 30, "frequency": 1, "monetary_idr": 55000},
                    {"recency_days": 350, "frequency": 1, "monetary_idr": 95000},
                ]
            }
        }
    )


class BatchPredictResponse(BaseModel):
    count: int = Field(..., description="Jumlah pelanggan yang diprediksi")
    predictions: List[PredictionResponse] = Field(
        ..., description="Daftar hasil prediksi untuk setiap pelanggan"
    )
