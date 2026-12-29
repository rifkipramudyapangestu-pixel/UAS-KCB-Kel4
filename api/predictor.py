import json
from pathlib import Path

import joblib
import pandas as pd

from api.schemas import CustomerRFMRequest, PredictionResponse

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "segmentation_pipeline.joblib"
META_PATH = BASE_DIR / "models" / "model_metadata.json"


class SegmentationPredictor:
    def __init__(self) -> None:
        self.pipeline = joblib.load(MODEL_PATH)
        with open(META_PATH, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)

    def predict_one(self, payload: CustomerRFMRequest) -> PredictionResponse:
        df_in = pd.DataFrame(
            [
                {
                    "recency_days": payload.recency_days,
                    "frequency": payload.frequency,
                    "monetary_idr": payload.monetary_idr,
                }
            ]
        )
        cluster_id = int(self.pipeline.predict(df_in)[0])
        distances = self.pipeline.transform(df_in)[0]
        info = self.metadata["clusters"].get(str(cluster_id), {})
        dist_map = {
            f"cluster_{i}": round(float(d), 4) for i, d in enumerate(distances)
        }
        return PredictionResponse(
            cluster_id=cluster_id,
            segment_name=info.get("segment_name", f"Cluster {cluster_id}"),
            description=info.get("description", "-"),
            recommended_action=info.get("recommended_action", "-"),
            input_features=payload,
            distance_to_centroid=round(float(distances[cluster_id]), 4),
            all_cluster_distances=dist_map,
            model_version=self.metadata.get("model_version", "1.0.0"),
        )
