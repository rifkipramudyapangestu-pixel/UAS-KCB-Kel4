# Outline & Panduan Presentasi Proyek UAS Kecerdasan Buatan (Kelompok 4)

- **Judul Proyek:** Sistem Segmentasi Pelanggan UMKM Percetakan Digital (*XYZ Print*) Berbasis RFM Clustering & REST API FastAPI
- **PIC Presentasi & Visualisasi:** Tatag Wildan Baihaqy (`250215031`) — *Role 4B: Data Visualization, Presentation Designer & Code Reviewer*
- **File Slide Final:** [Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx](Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx)
- **Aset Visual Pendukung:** `docs/charts/` (5 grafik resolusi 300 DPI) & `docs/screenshots/` (4 bukti uji Swagger UI `/docs`)
- **Estimasi Total Durasi:** **12–15 menit** (Presentasi Slide ~9 menit + Live Demo `/docs` ~4–5 menit)

---

## 1. Pembagian Peran Presentasi (5 Anggota Kelompok 4)

| Pembicara | NIM | Role | Slide yang Dibawakan | Estimasi |
| :--- | :---: | :--- | :--- | :---: |
| **Tatag Wildan Baihaqy** | `250215031` | Role 4B (Viz, Slide & Reviewer) | Slide 1 (Pembukaan), Slide 2 (Masalah & Solusi), Slide 12 (Penutup & Kesimpulan) | ~2,5 menit |
| **Afdila Dwiyani** | `250215001` | Role 1 (Data Engineer & EDA) | Slide 3 (Dataset & Audit Data Kotor), Slide 4 (EDA 18 Bulan & Rekayasa Fitur RFM) | ~2,5 menit |
| **Rifki Pramudya Pangestu** | `250215028` | Role 2 (PM & ML Modeling Lead) | Slide 5 (Preprocessing Skenario A2 vs OHE), Slide 6 (Tuning `k=2..8` & Komparasi 3 Algoritma), Slide 7 (Visualisasi PCA 2D) | ~3,5 menit |
| **Dea Ameliana Saputri** | `250215011` | Role 4A (Business Analyst & QA) | Slide 8 (Efek Pareto & 4 Segmen Promosi UMKM), Slide 10 (Hasil QA `pytest` 15/15 PASS) | ~2,5 menit |
| **Hazel Ransy Krishna** | `250215018` | Role 3 (Backend FastAPI Serving) | Slide 9 (Arsitektur `.joblib` → FastAPI), Slide 11 (**LIVE DEMO Swagger UI `/docs`**) | ~3,5 menit |

---

## 2. Susunan 12 Slide Presentasi

### Slide 1 — Sampul & Profil Kelompok 4 *(Tatag — 0,5 menit)*
- **Isi:** Judul lengkap proyek, mata kuliah (Kecerdasan Buatan, Semester 3 — D4 TRPL Politeknik Negeri Cilacap), dosen pengampu (Adlan Nugroho, S.Kom., M.T.I.), dan daftar 5 anggota beserta peran.
- **Pesan Utama:** Proyek ini merupakan solusi *Machine Learning End-to-End* dari data transaksi nyata UMKM percetakan hingga REST API FastAPI.

### Slide 2 — Latar Belakang Masalah & Justifikasi Unsupervised RFM *(Tatag — 1,5 menit)*
- **Isi:** 3 KPI kunci (*62,5% pembeli 1 kali*, *ketimpangan belanja Rp 2 ribu – Rp 111,98 juta*, *omzet Rp 909,04 juta / 2.194 pelanggan*), masalah promosi seragam (*one-size-fits-all*), serta alasan memilih **Unsupervised Learning (Clustering)** & **RFM** (tidak ada label bawaan di data transaksi).
- **Pesan Utama:** Segmentasi objektif berbasis data diperlukan agar anggaran promosi tepat sasaran.

### Slide 3 — Dataset Resmi & Audit Data Kotor *(Afdila — 1,2 menit)*
- **Isi:** Sumber resmi Zenodo (`DOI: 10.5281/zenodo.20790646`), catatan transparansi periode aktual **2 Mei 2024 – 31 Oktober 2025**, dan alur penyaringan data (**8.808 → 8.617 → 7.898 baris valid**, **5.545 faktur**, **2.194 pelanggan**): hapus `Unnamed: 7` (99,7% kosong), 191 duplikat, 719 baris Rp 0 (`MATA AYAM`), 1 anomali Rp 0,10 (`SI25040251`, sambil pertahankan `CUTTING STIKER` Rp 65/cm²), dan keputusan `TR`/`T-R`.
- **Pesan Utama:** Data mentah dijaga *immutable* dan setiap keputusan pembersihan memiliki justifikasi bisnis.

### Slide 4 — EDA Tren 18 Bulan & Rekayasa Fitur RFM *(Afdila — 1,3 menit)*
- **Visual Utama:** `docs/charts/01_eda_monthly_trend.png` (Tren Faktur & Omzet Bulanan Mei 2024 – Okt 2025).
- **Isi:** Puncak order Agustus 2025 (448 faktur) & puncak omzet Oktober 2025 (Rp 71,2 jt), produk unggulan (`BANNER OUTDOOR 280` 27,3% omzet), agregasi RFM (`snapshot_date = 2025-11-01`), ekstraksi 8 kategori produk, serta alasan **outlier B2B `P0008` (Rp 111,98 jt) tidak dibuang**.

### Slide 5 — Eksperimen Preprocessing: Selective `log1p` (A2) vs `OneHotEncoder` (B) *(Rifki — 1,2 menit)*
- **Visual Utama:** `docs/charts/02_preprocessing_scenarios.png`.
- **Isi:** Bukti kuantitatif mengapa **Skenario A2** (`log1p` khusus `frequency` & `monetary_idr`; `recency_days` skala asli + `StandardScaler`) mengungguli **A1** (`log1p` semua RFM) dan **B** (`OneHotEncoder` 8 kategori, Silhouette jatuh ke `0,2557`) pada seluruh 3 metrik (`Sil 0,3493`, `DBI 0,9264`, `CH 1.503,59`).

### Slide 6 — Hyperparameter Tuning (`k = 2..8`) & Perbandingan 3 Algoritma *(Rifki — 1,3 menit)*
- **Visual Utama:** `docs/charts/03_elbow_silhouette_k.png` + tabel ringkas komparasi **K-Means (`k=4`)**, **Agglomerative (`ward` & `average`)**, dan **DBSCAN**.
- **Isi:** Alasan memilih `k = 4` (*global optimum* DBI & CH + 4 persona bisnis jelas) dan mengapa K-Means dipilih untuk produksi (seimbang, terukur, satu-satunya yang mendukung `.predict()` via centroid; `Agglomerative average` gagal karena *chaining effect* 90,1% di 1 klaster).

### Slide 7 — Visualisasi Hasil Klaster: Proyeksi PCA 2D (`89,83%` Varians) *(Rifki — 1 menit)*
- **Visual Utama:** `docs/charts/04_pca_2d_clusters.png`.
- **Isi:** Interpretasi sebaran 4 klaster + centroid (`C0` Baru/Potensial, `C1` VIP/B2B Loyal, `C2` Aktif Reguler, `C3` Pasif/At-Risk) pada ruang 2D (`PC1 = 60,32%`, `PC2 = 29,51%`) dan kestabilan di 16 kombinasi hyperparameter.

### Slide 8 — Efek Pareto & Strategi Promosi UMKM *XYZ Print* *(Dea — 1,5 menit)*
- **Visual Utama:** `docs/charts/05_pareto_revenue_segments.png` + ringkasan strategi & porsi anggaran promo 4 segmen.
- **Isi:** **6,3% VIP (`Cluster 1`) menyumbang 53,4% omzet (Rp 485,54 jt)**; gabungan 2 segmen aktif (**31,9%**) menghasilkan **81,5% omzet (Rp 740,88 jt)**; strategi spesifik per segmen (retensi/harga grosir VIP, bundling Reguler, voucher 10% Baru, broadcast musiman At-Risk).

### Slide 9 — Arsitektur Model Serving: Pipeline `.joblib` → REST API FastAPI *(Hazel — 1,2 menit)*
- **Isi:** Diagram alur end-to-end (`customers_rfm_clean.csv` → `Pipeline(selective_log + StandardScaler + KMeans)` → `segmentation_pipeline.joblib` + `model_metadata.json` → FastAPI `lifespan` singleton → 4 endpoint: `/health`, `/model-info`, `/predict`, `/predict/batch` + validasi Pydantic).
- **Pesan Utama:** Menyatukan preprocessor dan model di 1 `.joblib` mencegah *training-serving skew*.

### Slide 10 — Bukti Pengujian Otomatis (`pytest` 15/15 PASS) & Swagger UI *(Dea — 1 menit)*
- **Visual Utama:** Screenshot `docs/screenshots/01_swagger_overview_health.jpg` & `docs/screenshots/02_predict_vip_200.jpg`.
- **Isi:** Ringkasan hasil QA: **15/15 test case PASSED (100%)**, 6/6 skenario negatif ditolak dengan `HTTP 422`, latensi `/predict` hanya **4,9–5,8 ms** (jauh di bawah target `< 200 ms`), output 100% cocok dengan `examples/sample_response.json`.

### Slide 11 — Skenario LIVE DEMO Swagger UI (`http://127.0.0.1:8000/docs`) *(Hazel — 3–4 menit)*
- **Isi:** Checklist urutan demo langsung di browser & 4 contoh payload JSON siap uji (VIP, Baru/Potensial, Pasif/At-Risk, dan Input Negatif `422`).
- **Langkah Live Demo:**
  1. Jalankan server dari laptop ber-**Python >= 3.11** (bebas *version warning*): `uvicorn api.main:app --reload`
  2. Buka `http://127.0.0.1:8000/docs`
  3. Klik `GET /health` → tunjukkan `{"status": "healthy", "model_loaded": true}`
  4. Klik `GET /model-info` → tunjukkan metrik (`Silhouette 0,3493`) & 4 segmen bisnis
  5. Klik `POST /predict` dengan profil **VIP** (`R=14, F=8, M=1.850.000` → `cluster_id: 1`) lalu profil **Pasif** (`R=420, F=1, M=50.000` → `cluster_id: 3`)
  6. Klik `POST /predict` dengan input negatif (`monetary_idr: -5000`) → tunjukkan validasi Pydantic mengembalikan **`422 Unprocessable Entity`**

### Slide 12 — Kesimpulan, Dampak Bisnis & Kesiapan Tanya Jawab *(Tatag — 0,5 menit)*
- **Isi:** 4 poin kesimpulan kunci end-to-end (Data bersih → Model K-Means A2 optimal → Efek Pareto terkuak → REST API siap pakai 15/15 PASS) & ajakan sesi tanya jawab bersama dosen.

---

## 3. Checklist Sebelum Presentasi
- [ ] Pastikan server FastAPI dijalankan dari environment **Python >= 3.11** dengan `scikit-learn==1.10.0` sesuai `requirements.txt`.
- [ ] Siapkan tab browser `http://127.0.0.1:8000/docs` dan teks payload JSON sebelum giliran maju.
- [ ] Pastikan seluruh 5 anggota sudah membaca `docs/qa_study_guide.md` dan berlatih menjawab 6 pertanyaan inti secara bergantian.
