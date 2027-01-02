# Outline & Panduan Presentasi Proyek UAS Kecerdasan Buatan (Kelompok 4)

- **Judul Proyek:** Sistem Segmentasi Pelanggan UMKM Percetakan Digital (*XYZ Print*) Berbasis RFM Clustering & REST API FastAPI
- **PIC Presentasi & Visualisasi:** Tatag Wildan Baihaqy (`250215031`) — *Role 4B: Data Visualization, Presentation Designer & Code Reviewer*
- **File Slide Final:** [Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx](Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx) *(12 slide widescreen 16:9)*
- **Aset Visual Pendukung:** `docs/charts/` (5 grafik resolusi 300 DPI) & `docs/screenshots/` (bukti uji Swagger UI `/docs`)
- **Estimasi Total Durasi:** **12–15 menit** (Presentasi Slide ~9–10 menit + Live Demo `/docs` ~3–4 menit)

---

## 1. Pembagian Giliran Bicara (Selaras dengan Panduan Kerja Tahap 5)

| Urutan | Penyaji | NIM | Peran & Fokus Bicara | Slide | Estimasi |
| :-: | :--- | :---: | :--- | :---: | :---: |
| **1** | **Rifki Pramudya Pangestu** | `250215028` | Pembukaan, latar belakang masalah & gambaran solusi end-to-end | Slide 1–2 | 2,0 menit |
| **2** | **Afdila Dwiyani** | `250215001` | Dataset resmi Zenodo, 7 aturan cleaning, EDA tren 18 bulan & agregasi RFM | Slide 3–4 | 2,5 menit |
| **3** | **Rifki Pramudya Pangestu** | `250215028` | Eksperimen preprocessing A2 vs OHE, tuning `k=2..8`, 3 algoritma & PCA 2D | Slide 5–7 | 3,0 menit |
| **4** | **Dea Ameliana Saputri** | `250215011` | Efek Pareto, strategi promosi 4 segmen & hasil QA otomatis `pytest` 15/15 PASS | Slide 8 & 10 | 2,5 menit |
| **5** | **Hazel Ransy Krishna** | `250215018` | Arsitektur `.joblib` → FastAPI & **LIVE DEMO langsung di Swagger UI `/docs`** | Slide 9 & 11 | 3,0 menit |
| **6** | **Tatag Wildan Baihaqy** | `250215031` | Ringkasan kualitas visual, validasi end-to-end, kesimpulan, penutup & **Moderator Q&A** | Slide 12 | 1,5 menit |

> **Catatan Tata Letak Slide vs Panduan Kerja Tahap 5:** Total tetap **12 slide** padat dan visual. Demi kenyamanan tampilan di proyektor, *Tuning `k=2..8`* & *Perbandingan 3 Algoritma* digabung rapi di **Slide 6**, sementara **Live Demo `/docs` (Slide 11)** dan **Kesimpulan & Penutup (Slide 12)** dipisah agar payload JSON demo terbaca jelas dari jauh.

---

## 2. Rincian Isi 12 Slide Presentasi

### Slide 1 — Sampul & Profil Kelompok 4 *(Rifki — 0,5 menit)*
- Judul lengkap proyek, mata kuliah (Kecerdasan Buatan, Semester 3 — D4 TRPL Politeknik Negeri Cilacap), dosen pengampu (Adlan Nugroho, S.Kom., M.T.I.), dan daftar 5 anggota beserta peran.

### Slide 2 — Latar Belakang Masalah & Justifikasi Unsupervised RFM *(Rifki — 1,5 menit)*
- 3 KPI kunci (*62,5% pembeli 1 kali*, *ketimpangan belanja Rp 2 ribu – Rp 111,98 juta*, *omzet Rp 909,04 juta / 2.194 pelanggan*), masalah promosi seragam (*one-size-fits-all*), serta alasan memilih **Unsupervised Learning (Clustering)** & **RFM**.

### Slide 3 — Dataset Resmi & Audit Pembersihan Data *(Afdila — 1,2 menit)*
- Sumber resmi Zenodo (`DOI: 10.5281/zenodo.20790646`), transparansi periode aktual **2 Mei 2024 – 31 Oktober 2025**, dan alur penyaringan data (**8.808 → 8.617 → 7.898 baris valid**, **5.545 faktur**, **2.194 pelanggan**).

### Slide 4 — EDA Tren 18 Bulan & Rekayasa Fitur RFM *(Afdila — 1,3 menit)*
- Visual: `docs/charts/01_eda_monthly_trend.png`.
- Puncak order Agt 2025 (448 faktur) & puncak omzet Okt 2025 (Rp 71,2 jt), produk unggulan (`BANNER OUTDOOR 280` 27,3% omzet), 8 kategori produk (98,2% terpetakan), `snapshot_date = 2025-11-01`, dan alasan **outlier B2B `P0008` tidak dibuang**.

### Slide 5 — Eksperimen Preprocessing: Selective `log1p` (A2) vs `OneHotEncoder` (B) *(Rifki — 1,0 menit)*
- Visual: `docs/charts/02_preprocessing_scenarios.png`.
- Bukti kuantitatif mengapa **Skenario A2** (`log1p` khusus `frequency` & `monetary_idr`; `recency_days` skala asli + `StandardScaler`) mengungguli **A1** (`log1p` semua) dan **B** (`OneHotEncoder`, Silhouette jatuh ke `0,2557`).

### Slide 6 — Hyperparameter Tuning (`k = 2..8`) & Perbandingan 3 Algoritma *(Rifki — 1,0 menit)*
- Visual: `docs/charts/03_elbow_silhouette_k.png` + tabel komparasi **K-Means (`k=4`)**, **Agglomerative (`ward` & `average`)**, dan **DBSCAN**.
- Alasan memilih `k = 4` (*global optimum* DBI `0,9264` & CH `1.503,59`) dan K-Means (seimbang, satu-satunya yang mendukung `.predict()` via centroid; `Agglomerative average` gagal akibat *chaining effect* 90,1% di 1 klaster).

### Slide 7 — Visualisasi Hasil Klaster: Proyeksi PCA 2D (`89,83%` Varians) *(Rifki — 1,0 menit)*
- Visual: `docs/charts/04_pca_2d_clusters.png` + 4 kartu persona (`C1` VIP, `C2` Aktif Reguler, `C0` Baru/Potensial, `C3` Pasif/At-Risk).

### Slide 8 — Efek Pareto & Strategi Promosi UMKM *XYZ Print* *(Dea — 1,5 menit)*
- Visual: `docs/charts/05_pareto_revenue_segments.png` + matriks strategi & porsi anggaran promo (35% / 30% / 20% / 15%).
- **6,3% VIP (`Cluster 1`) menyumbang 53,4% omzet (Rp 485,54 jt)**; gabungan 2 segmen aktif (**31,9%**) menghasilkan **81,5% omzet (Rp 740,88 jt)**.

### Slide 9 — Arsitektur Model Serving: Pipeline `.joblib` → REST API FastAPI *(Hazel — 1,0 menit)*
- Diagram alur end-to-end (`Notebook 02` → `segmentation_pipeline.joblib` + `model_metadata.json` → FastAPI `lifespan` singleton → validasi Pydantic → 4 endpoint JSON `/health`, `/model-info`, `/predict`, `/predict/batch`).

### Slide 10 — Bukti Pengujian Otomatis (`pytest` 15/15 PASS) & Swagger UI *(Dea — 1,0 menit)*
- Grid 2×2 screenshot **4/4 endpoint Swagger UI terverifikasi** (`GET /health`, `GET /model-info`, `POST /predict` VIP dari PNG Hazel + `POST /predict/batch` tereksekusi dari Dea) + ringkasan QA: **15/15 PASSED (100%)**, 6/6 negative test → `HTTP 422`, latensi `/predict` **~5–7 ms** (`4,9–5,8 ms` uji warm Dea; rata-rata `7,20 ms` uji Rifki; jauh di bawah `< 200 ms`).

### Slide 11 — Skenario LIVE DEMO Swagger UI (`http://127.0.0.1:8000/docs`) *(Hazel — 2,0 menit)*
1. Jalankan server dari laptop ber-**Python >= 3.11** (bebas *version warning*): `uvicorn api.main:app --reload --host 127.0.0.1 --port 8000`
2. `GET /health` → tunjukkan `{"status": "healthy", "model_loaded": true}`
3. `GET /model-info` → tunjukkan metrik (`Silhouette 0,3493`) & 4 segmen bisnis
4. `POST /predict` → uji profil **VIP** (`R=14, F=8, M=1.850.000` → `Cluster 1`) vs **Pasif** (`R=420, F=1, M=50.000` → `Cluster 3`)
5. `POST /predict/batch` → kirim 4 profil sekaligus (`count: 4`)
6. `POST /predict` negatif (`monetary_idr: -5000`) → tunjukkan **`422 Unprocessable Entity`**

### Slide 12 — Kesimpulan, Dampak Bisnis & Sesi Tanya Jawab *(Tatag — 1,5 menit)*
- Ringkasan kualitas visual & validasi end-to-end (data bersih → K-Means A2 optimal → efek Pareto nyata → REST API 15/15 PASS) sekaligus membuka & memoderasi sesi Q&A bersama dosen.

---

## 3. Checklist Sebelum Presentasi
- [ ] Pastikan server FastAPI dijalankan dari environment **Python >= 3.11** (`scikit-learn==1.10.0`) agar terminal 100% bebas warning.
- [ ] Siapkan tab browser `http://127.0.0.1:8000/docs` dan payload JSON demo sebelum giliran maju.
- [ ] Seluruh 5 anggota wajib menguasai **22 pertanyaan** di [qa_study_guide.md](qa_study_guide.md) (terutama 6 Pertanyaan Wajib Inti).
