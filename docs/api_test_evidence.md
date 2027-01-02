# Bukti Pengujian REST API FastAPI — UMKM XYZ Print

- **PIC QA Testing:** Dea Ameliana Saputri (`250215011`) — *Role 4A: Business Analyst & QA Testing Lead*
- **Branch:** `feat/tests-qa`
- **Tanggal Pengujian:** 30 Desember 2026 *(Pembaruan bukti visual 4/4 endpoint: 2 Januari 2027)*
- **Lingkungan Pengujian:** Windows, Python `3.10.6` (`.venv`), `pytest 9.2.0`, `fastapi 0.162.5`, `pydantic 2.14.4`, `httpx 0.29.0`
- **Acuan Kontrak:** [PRD Bab 5.4 & 5.5](PRD_UAS_KCB_Customer_Segmentation.md), [sample_request.json](../examples/sample_request.json), [sample_response.json](../examples/sample_response.json)

---

## 1. Ringkasan Hasil Pengujian Otomatis (`pytest`)

| Metrik Pengujian | Target (PRD Bab 5.5) | Hasil Aktual | Status |
| :--- | :---: | :---: | :---: |
| Jumlah skenario uji di `tests/test_api.py` | Minimal 6 kasus uji | **15 kasus uji** | **LULUS** |
| Tingkat kelulusan (*Pass Rate*) | 100% PASS | **15/15 PASSED (100%)** | **LULUS** |
| Validasi input tidak valid (negatif/nol/field hilang/batch kosong) | HTTP `422 Unprocessable Entity` | **6/6 kasus ditolak dengan HTTP `422`** | **LULUS** |
| Latensi `POST /predict` (lokal, warm) | `< 200 ms` | **4,90 – 5,76 ms** | **LULUS** |
| Kesesuaian output aktual vs `examples/sample_response.json` | 100% identik | **Identik hingga 4 angka desimal** | **LULUS** |

---

## 2. Log Terminal Pengujian Otomatis (`pytest -v`)

Perintah yang dijalankan dari folder root proyek:

```powershell
.\.venv\Scripts\pytest.exe -v
```

Output aktual terminal:

```text
============================= test session starts =============================
platform win32 -- Python 3.10.6, pytest-9.2.0, pluggy-1.7.0 -- D:\SEMESTER 3\KB\UAS-KCB-Kel4-main\UAS-KCB-Kel4-main\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\SEMESTER 3\KB\UAS-KCB-Kel4-main\UAS-KCB-Kel4-main
plugins: anyio-4.16.0
collecting ... collected 15 items

tests/test_api.py::test_health_check PASSED                              [  6%]
tests/test_api.py::test_model_info PASSED                                [ 13%]
tests/test_api.py::test_predict_single_valid_vip PASSED                  [ 20%]
tests/test_api.py::test_predict_four_customer_profiles[payload0-1-VIP / B2B Loyal] PASSED [ 26%]
tests/test_api.py::test_predict_four_customer_profiles[payload1-2-Pelanggan Aktif Reguler] PASSED [ 33%]
tests/test_api.py::test_predict_four_customer_profiles[payload2-0-Pelanggan Baru / Potensial] PASSED [ 40%]
tests/test_api.py::test_predict_four_customer_profiles[payload3-3-Pelanggan Pasif / At-Risk] PASSED [ 46%]
tests/test_api.py::test_predict_batch_valid PASSED                       [ 53%]
tests/test_api.py::test_predict_invalid_negative_monetary PASSED         [ 60%]
tests/test_api.py::test_predict_invalid_zero_monetary PASSED             [ 66%]
tests/test_api.py::test_predict_invalid_zero_frequency PASSED            [ 73%]
tests/test_api.py::test_predict_invalid_negative_recency PASSED          [ 80%]
tests/test_api.py::test_predict_missing_field PASSED                     [ 86%]
tests/test_api.py::test_predict_batch_empty_customers PASSED             [ 93%]
tests/test_api.py::test_predict_latency_under_200ms PASSED               [100%]

======================= 15 passed, 7 warnings in 14.75s =======================
```

> **Catatan QA tentang Warning & Pembaruan Log Python >= 3.11:** 5 dari 7 warning berasal dari `InconsistentVersionWarning` karena `models/segmentation_pipeline.joblib` diekspor pada `scikit-learn 1.10.0` (Python >= 3.11), sedangkan laptop QA ini menggunakan Python `3.10.6` (`scikit-learn 1.7.2`). Seluruh angka prediksi dan jarak centroid terverifikasi **100% identik** dengan `examples/sample_response.json`. Untuk presentasi/live demo dan pembaruan log final bersih (**0 warning**), jalankan `.\.venv\Scripts\pytest.exe -v` pada environment Python >= 3.11 (`scikit-learn 1.10.0`) sesuai `requirements.txt` lalu ganti blok log di atas dengan output aktualnya.

---

## 3. Matriks Skenario & Bukti Payload Request / Response Nyata

### 3.1 `GET /health` — Cek Kesiapan Layanan & Model
- **Status HTTP:** `200 OK`
- **Response JSON Aktual:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### 3.2 `GET /model-info` — Metadata Model & 4 Segmen
- **Status HTTP:** `200 OK`
- **Verifikasi:** Mengembalikan isi lengkap [models/model_metadata.json](../models/model_metadata.json) mencakup `model_version: "1.0.0"`, `n_clusters: 4`, `n_training_customers: 2194`, `feature_columns: ["recency_days", "frequency", "monetary_idr"]`, metrik evaluasi (`silhouette_score: 0.3493`, `davies_bouldin_index: 0.9264`, `calinski_harabasz_score: 1503.59`, `pca_2d_explained_variance_pct: 89.83`), serta detail ke-4 klaster.

### 3.3 `POST /predict` — Pengujian 4 Profil Pelanggan Kontras

#### Kasus A — Profil VIP / B2B Loyal (Mengacu `examples/sample_request.json` & `examples/sample_response.json`)
- **Request JSON:**
```json
{
  "recency_days": 14,
  "frequency": 8,
  "monetary_idr": 1850000
}
```
- **Status HTTP:** `200 OK`
- **Response JSON Aktual:**
```json
{
  "cluster_id": 1,
  "segment_name": "VIP / B2B Loyal",
  "description": "Pelanggan bernilai tertinggi dengan frekuensi repeat order sangat tinggi, belanja jutaan Rupiah, dan transaksi terbaru aktif.",
  "recommended_action": "Berikan skema harga grosir bertingkat, jalur prioritas antrean cetak, termin pembayaran fleksibel, dan PIC WhatsApp khusus.",
  "input_features": {
    "recency_days": 14,
    "frequency": 8,
    "monetary_idr": 1850000.0
  },
  "distance_to_centroid": 0.8277,
  "all_cluster_distances": {
    "cluster_0": 3.9409,
    "cluster_1": 0.8277,
    "cluster_2": 2.2772,
    "cluster_3": 4.2257
  },
  "model_version": "1.0.0"
}
```

#### Kasus B — Profil Pelanggan Aktif Reguler (`200 OK`, `5,57 ms`)
- **Request JSON:** `{"recency_days": 95, "frequency": 3, "monetary_idr": 300000}`
- **Hasil Aktual:** `cluster_id: 2`, `segment_name: "Pelanggan Aktif Reguler"`, `distance_to_centroid: 0.2508`.

#### Kasus C — Profil Pelanggan Baru / Potensial (`200 OK`, `5,76 ms`)
- **Request JSON:** `{"recency_days": 12, "frequency": 1, "monetary_idr": 85000}`
- **Hasil Aktual:** `cluster_id: 0`, `segment_name: "Pelanggan Baru / Potensial"`, `distance_to_centroid: 0.8496`.

#### Kasus D — Profil Pelanggan Pasif / At-Risk (`200 OK`, `4,90 ms`)
- **Request JSON:** `{"recency_days": 420, "frequency": 1, "monetary_idr": 50000}`
- **Hasil Aktual:** `cluster_id: 3`, `segment_name: "Pelanggan Pasif / At-Risk"`, `distance_to_centroid: 0.7454`.

### 3.4 `POST /predict/batch` — Prediksi Multi Pelanggan Sekaligus
- **Request JSON (4 pelanggan sekaligus):**
```json
{
  "customers": [
    {"recency_days": 14, "frequency": 8, "monetary_idr": 1850000},
    {"recency_days": 95, "frequency": 3, "monetary_idr": 300000},
    {"recency_days": 30, "frequency": 1, "monetary_idr": 55000},
    {"recency_days": 350, "frequency": 1, "monetary_idr": 95000}
  ]
}
```
- **Status HTTP:** `200 OK` (`14,31 ms`)
- **Ringkasan Response Aktual:** `count: 4`, memetakan secara akurat ke:
  1. Index 0 → `cluster_id: 1` (`VIP / B2B Loyal`, dist `0.8277`)
  2. Index 1 → `cluster_id: 2` (`Pelanggan Aktif Reguler`, dist `0.2508`)
  3. Index 2 → `cluster_id: 0` (`Pelanggan Baru / Potensial`, dist `0.6257`)
  4. Index 3 → `cluster_id: 3` (`Pelanggan Pasif / At-Risk`, dist `0.1748`)

### 3.5 Negative Testing — Validasi Input Tidak Valid (`HTTP 422`)
- **Request JSON (nilai `monetary_idr` negatif):**
```json
{
  "recency_days": 10,
  "frequency": 2,
  "monetary_idr": -5000
}
```
- **Status HTTP:** `422 Unprocessable Entity`
- **Response JSON Aktual:**
```json
{
  "detail": [
    {
      "type": "greater_than",
      "loc": ["body", "monetary_idr"],
      "msg": "Input should be greater than 0",
      "input": -5000,
      "ctx": {"gt": 0.0}
    }
  ]
}
```
Seluruh kasus negatif lain (`monetary_idr: 0`, `frequency: 0`, `recency_days: -1`, field `monetary_idr` hilang, serta `customers: []` pada `/predict/batch`) juga tervalidasi ditolak bersih dengan status **`422 Unprocessable Entity`**.

---

## 4. Bukti Screenshot Pengujian Swagger UI (`http://127.0.0.1:8000/docs`)

Pengujian manual dilakukan langsung melalui dokumentasi interaktif Swagger UI (`http://127.0.0.1:8000/docs`) dengan server lokal `uvicorn api.main:app`, mencakup seluruh **4/4 endpoint** (`/health`, `/model-info`, `/predict`, `/predict/batch`) serta skenario validasi error `422`:

| No | File Bukti Screenshot | Skenario & Hasil Terverifikasi |
| :-: | :--- | :--- |
| 1 | `docs/screenshots/01_swagger_overview_health.jpg` | `GET /health` → HTTP `200 OK`, `{"status": "healthy", "model_loaded": true}` |
| 2 | `docs/screenshots/02_predict_vip_200.jpg` | `POST /predict` (profil VIP: R=14, F=8, M=1.850.000) → HTTP `200 OK`, `cluster_id: 1` (`VIP / B2B Loyal`) |
| 3 | `docs/screenshots/03_predict_batch_200.jpg` | `POST /predict/batch` (4 pelanggan sekaligus) → HTTP `200 OK`, `count: 4` |
| 4 | `docs/screenshots/04_predict_invalid_422.jpg` | `POST /predict` (input tidak valid `monetary_idr: -5000`) → HTTP `422 Unprocessable Entity` |
| 5 | `docs/screenshots/05_model_info_200.jpg` | `GET /model-info` → HTTP `200 OK`, mengembalikan metadata model, metrik evaluasi (`Silhouette 0.3493`, `DBI 0.9264`, `CH 1503.59`, `PCA 2D 89.83%`), dan profil 4 segmen klaster |

### 4.1 `GET /health` (`200 OK`)
![Swagger Overview & Health](screenshots/01_swagger_overview_health.jpg)

### 4.2 `POST /predict` — Profil VIP / B2B Loyal (`200 OK`)
![POST /predict VIP 200 OK](screenshots/02_predict_vip_200.jpg)

### 4.3 `POST /predict/batch` — 4 Pelanggan Sekaligus (`200 OK`)
![POST /predict/batch 200 OK](screenshots/03_predict_batch_200.jpg)

### 4.4 `POST /predict` — Validasi Input Negatif (`422 Unprocessable Entity`)
![POST /predict Invalid 422](screenshots/04_predict_invalid_422.jpg)

### 4.5 `GET /model-info` — Metadata Model & 4 Segmen (`200 OK`)
![GET /model-info 200 OK](screenshots/05_model_info_200.jpg)
