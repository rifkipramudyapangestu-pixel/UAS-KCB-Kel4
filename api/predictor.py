"""Modul pemuatan artefak model (.joblib & metadata .json) serta logika prediksi RFM."""

import json
from pathlib import Path
from typing import Any, Dict

import joblib
import pandas as pd

from api.schemas import CustomerRFMRequest, PredictionResponse

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "segmentation_pipeline.joblib"
META_PATH = BASE_DIR / "models" / "model_metadata.json"


class SegmentationPredictor:
    """Wrapper inference singleton untuk pipeline clustering RFM terlatih."""

    def __init__(
        self, model_path: Path = MODEL_PATH, meta_path: Path = META_PATH
    ) -> None:
        if not model_path.exists():
            raise FileNotFoundError(f"Artefak model tidak ditemukan: {model_path}")
        if not meta_path.exists():
            raise FileNotFoundError(f"Metadata model tidak ditemukan: {meta_path}")

        self.pipeline = joblib.load(model_path)
        with open(meta_path, "r", encoding="utf-8") as f:
            self.metadata: Dict[str, Any] = json.load(f)

        self.feature_columns = self.metadata.get(
            "feature_columns", ["recency_days", "frequency", "monetary_idr"]
        )

    def predict_one(self, payload: CustomerRFMRequest) -> PredictionResponse:
        """Memprediksi segmen untuk 1 pelanggan baru dari fitur RFM."""
        row = {
            "recency_days": payload.recency_days,
            "frequency": payload.frequency,
            "monetary_idr": payload.monetary_idr,
        }
        df_in = pd.DataFrame([row], columns=self.feature_columns)

        cluster_id = int(self.pipeline.predict(df_in)[0])
        distances = self.pipeline.transform(df_in)[0]

        cluster_info = self.metadata.get("clusters", {}).get(str(cluster_id), {})
        distance_map = {
            f"cluster_{i}": round(float(d), 4) for i, d in enumerate(distances)
        }

        return PredictionResponse(
            cluster_id=cluster_id,
            segment_name=cluster_info.get("segment_name", f"Cluster {cluster_id}"),
            description=cluster_info.get("description", "-"),
            recommended_action=cluster_info.get("recommended_action", "-"),
            input_features=payload,
            distance_to_centroid=round(float(distances[cluster_id]), 4),
            all_cluster_distances=distance_map,
            model_version=self.metadata.get("model_version", "1.0.0"),
        )
