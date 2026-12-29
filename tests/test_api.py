r"""Automated QA Test Suite — REST API Segmentasi Pelanggan UMKM XYZ Print.

PIC: Dea Ameliana Saputri (Role 4A — Business Analyst & QA Testing Lead)
Cakupan: Memenuhi PRD Bab 5.4, Bab 5.5 (NFR #2 & #3), serta Bab 6.2 Role 4A.
Jalankan dengan:
    .\.venv\Scripts\pytest.exe -v
"""

import json
import sys
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from api.main import app  # noqa: E402

SAMPLE_REQUEST_PATH = BASE_DIR / "examples" / "sample_request.json"
SAMPLE_RESPONSE_PATH = BASE_DIR / "examples" / "sample_response.json"


@pytest.fixture(scope="module")
def client():
    """Inisialisasi TestClient sekali per modul agar lifespan startup FastAPI berjalan."""
    with TestClient(app) as test_client:
        yield test_client


# ---------------------------------------------------------------------------
# 1. Endpoint Sistem (/health & /model-info)
# ---------------------------------------------------------------------------


def test_health_check(client: TestClient):
    """GET /health harus mengembalikan 200 OK dengan model_loaded = True."""
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["model_loaded"] is True


def test_model_info(client: TestClient):
    """GET /model-info harus mengembalikan metadata lengkap model dan 4 segmen klaster."""
    response = client.get("/model-info")
    assert response.status_code == 200
    body = response.json()

    assert body["model_version"] == "1.0.0"
    assert body["n_clusters"] == 4
    assert body["n_training_customers"] == 2194
    assert body["feature_columns"] == ["recency_days", "frequency", "monetary_idr"]

    metrics = body["metrics"]
    assert "silhouette_score" in metrics
    assert "davies_bouldin_index" in metrics
    assert "calinski_harabasz_score" in metrics

    clusters = body["clusters"]
    assert set(clusters.keys()) == {"0", "1", "2", "3"}
    for cluster_data in clusters.values():
        assert cluster_data["segment_name"]
        assert cluster_data["description"]
        assert cluster_data["recommended_action"]


# ---------------------------------------------------------------------------
# 2. Endpoint Prediksi Valid (/predict & /predict/batch)
# ---------------------------------------------------------------------------


def test_predict_single_valid_vip(client: TestClient):
    """POST /predict dengan sample_request.json harus cocok dengan sample_response.json."""
    sample_req = json.loads(SAMPLE_REQUEST_PATH.read_text(encoding="utf-8"))
    expected_res = json.loads(SAMPLE_RESPONSE_PATH.read_text(encoding="utf-8"))

    response = client.post("/predict", json=sample_req)
    assert response.status_code == 200
    body = response.json()

    assert body["cluster_id"] == expected_res["cluster_id"] == 1
    assert body["segment_name"] == expected_res["segment_name"] == "VIP / B2B Loyal"
    assert body["description"] == expected_res["description"]
    assert body["recommended_action"] == expected_res["recommended_action"]
    assert body["model_version"] == "1.0.0"

    assert set(body["all_cluster_distances"].keys()) == {
        "cluster_0",
        "cluster_1",
        "cluster_2",
        "cluster_3",
    }
    assert body["distance_to_centroid"] == body["all_cluster_distances"]["cluster_1"]
    assert body["distance_to_centroid"] == min(body["all_cluster_distances"].values())


@pytest.mark.parametrize(
    "payload,expected_cluster,expected_segment",
    [
        (
            {"recency_days": 14, "frequency": 8, "monetary_idr": 1850000},
            1,
            "VIP / B2B Loyal",
        ),
        (
            {"recency_days": 95, "frequency": 3, "monetary_idr": 300000},
            2,
            "Pelanggan Aktif Reguler",
        ),
        (
            {"recency_days": 12, "frequency": 1, "monetary_idr": 85000},
            0,
            "Pelanggan Baru / Potensial",
        ),
        (
            {"recency_days": 420, "frequency": 1, "monetary_idr": 50000},
            3,
            "Pelanggan Pasif / At-Risk",
        ),
    ],
)
def test_predict_four_customer_profiles(
    client: TestClient, payload, expected_cluster, expected_segment
):
    """POST /predict harus mengelompokkan 4 profil pelanggan kontras ke segmen yang tepat."""
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    body = response.json()

    assert body["cluster_id"] == expected_cluster
    assert body["segment_name"] == expected_segment
    assert len(body["recommended_action"]) > 10
    assert body["distance_to_centroid"] >= 0


def test_predict_batch_valid(client: TestClient):
    """POST /predict/batch harus memproses banyak pelanggan sekaligus dan mengembalikan count akurat."""
    payload = {
        "customers": [
            {"recency_days": 14, "frequency": 8, "monetary_idr": 1850000},
            {"recency_days": 95, "frequency": 3, "monetary_idr": 300000},
            {"recency_days": 30, "frequency": 1, "monetary_idr": 55000},
            {"recency_days": 350, "frequency": 1, "monetary_idr": 95000},
        ]
    }
    response = client.post("/predict/batch", json=payload)
    assert response.status_code == 200
    body = response.json()

    assert body["count"] == 4
    assert len(body["predictions"]) == 4
    predicted_clusters = [item["cluster_id"] for item in body["predictions"]]
    assert predicted_clusters == [1, 2, 0, 3]


# ---------------------------------------------------------------------------
# 3. Validasi Input Tidak Valid — Negative Testing (HTTP 422)
# ---------------------------------------------------------------------------


def test_predict_invalid_negative_monetary(client: TestClient):
    """POST /predict dengan monetary_idr negatif harus ditolak dengan HTTP 422."""
    response = client.post(
        "/predict",
        json={"recency_days": 10, "frequency": 2, "monetary_idr": -5000},
    )
    assert response.status_code == 422


def test_predict_invalid_zero_monetary(client: TestClient):
    """POST /predict dengan monetary_idr = 0 harus ditolak dengan HTTP 422."""
    response = client.post(
        "/predict",
        json={"recency_days": 10, "frequency": 2, "monetary_idr": 0},
    )
    assert response.status_code == 422


def test_predict_invalid_zero_frequency(client: TestClient):
    """POST /predict dengan frequency = 0 harus ditolak dengan HTTP 422."""
    response = client.post(
        "/predict",
        json={"recency_days": 10, "frequency": 0, "monetary_idr": 50000},
    )
    assert response.status_code == 422


def test_predict_invalid_negative_recency(client: TestClient):
    """POST /predict dengan recency_days negatif harus ditolak dengan HTTP 422."""
    response = client.post(
        "/predict",
        json={"recency_days": -1, "frequency": 2, "monetary_idr": 50000},
    )
    assert response.status_code == 422


def test_predict_missing_field(client: TestClient):
    """POST /predict dengan field wajib hilang (monetary_idr) harus ditolak dengan HTTP 422."""
    response = client.post(
        "/predict",
        json={"recency_days": 10, "frequency": 2},
    )
    assert response.status_code == 422


def test_predict_batch_empty_customers(client: TestClient):
    """POST /predict/batch dengan daftar customers kosong harus ditolak dengan HTTP 422."""
    response = client.post("/predict/batch", json={"customers": []})
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# 4. Non-Functional Requirement — Performa Respons (< 200 ms)
# ---------------------------------------------------------------------------


def test_predict_latency_under_200ms(client: TestClient):
    """NFR Performa (PRD Bab 5.5): waktu respons /predict lokal harus < 200 ms."""
    payload = {"recency_days": 14, "frequency": 8, "monetary_idr": 1850000}
    # Warm-up 1x agar overhead inisialisasi internal tidak bias
    client.post("/predict", json=payload)

    start = time.perf_counter()
    response = client.post("/predict", json=payload)
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    assert response.status_code == 200
    assert elapsed_ms < 200.0, f"Latensi /predict terlalu tinggi: {elapsed_ms:.2f} ms"
