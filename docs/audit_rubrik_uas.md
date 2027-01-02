# Audit Kepatuhan Rubrik UAS & Checklist Final Proyek (Kelompok 4)

- **Auditor QA:** Dea Ameliana Saputri (`250215011`) — *Role 4A: Business Analyst & QA Testing Lead*
- **Tanggal Audit:** 30 Desember 2026 *(Pembaruan Audit Tahap 5: 2 Januari 2027)*
- **Acuan Rubrik Resmi:** [CBL_AI_2026_TRPL.docx](../CBL_AI_2026_TRPL.docx) & [PRD Bab 2.3 & Bab 10](PRD_UAS_KCB_Customer_Segmentation.md)

---

## 1. Audit 9 Komponen Rubrik Penilaian Kelompok (`CBL_AI_2026_TRPL.docx`)

> **Pengingat Rumus Nilai Akhir:** $\text{Nilai UAS} = \text{Nilai Kelompok} \times \text{Persentase Nilai Individu}$

| No | Komponen Rubrik (`CBL_AI_2026_TRPL.docx`) | Bobot | Artefak Terverifikasi di Repositori | Status Audit | Catatan & Tindak Lanjut |
| :-: | :--- | :-: | :--- | :---: | :--- |
| **1** | **Identifikasi & perumusan masalah** | 10% | `docs/PRD_UAS_KCB_Customer_Segmentation.md` (Bab 2), `docs/analisis_bisnis_strategi_promosi.md`, `notebooks/01_eda_preprocessing.ipynb` | **Terpenuhi (Tunggu Laporan)** | Tinggal dikompilasi ke Bab 1 `docs/laporan_akhir.md` oleh Afdila. |
| **2** | **Pengumpulan & eksplorasi data (EDA)** | 10% | `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv` (8.808 baris, Zenodo DOI `10.5281/zenodo.20790646`), `data/data_dictionary.md`, `notebooks/01_eda_preprocessing.ipynb` (15 sel: 10 Markdown, 5 kode, 0 error) | **Terpenuhi** | Sumber resmi, audit 7 masalah kualitas data, & transparansi periode Mei 2024 – Okt 2025 terdokumentasi rapi. |
| **3** | **Preprocessing & persiapan data** | 10% | `notebooks/01_eda_preprocessing.ipynb`, `data/processed/customers_rfm_clean.csv` (**2.194 baris, 2.194 ID unik, 0 null, 7 kolom sesuai kontrak**) | **Terpenuhi** | Cleaning `Unnamed: 7`, dedup 191 baris, filter Rp 0 & anomali Rp 0,1, ekstraksi 8 kategori produk, serta *Selective `log1p`* + `StandardScaler` di Pipeline. |
| **4** | **Pembangunan model ML** | 10% | `notebooks/02_modeling_evaluation.ipynb` (22 sel: 15 Markdown, 7 kode, 0 error) | **Terpenuhi** | Membandingkan 3 algoritma (K-Means, Agglomerative, DBSCAN) + eksperimen Skenario A (RFM murni) vs Skenario B (`OneHotEncoder(dominant_category)`). |
| **5** | **Evaluasi & optimasi model** | 10% | `notebooks/02_modeling_evaluation.ipynb`, `models/model_metadata.json`, `data/processed/customers_rfm_clustered.csv`, `docs/analisis_bisnis_strategi_promosi.md` | **Terpenuhi** | Tuning `k=2..8`, metrik lengkap (Silhouette `0,3493`, DBI `0,9264`, CH `1503,59`, PCA 2D `89,83%`), profil bisnis & strategi promosi 4 segmen. |
| **6** | **Integrasi pipeline & REST API** | 10% | `models/segmentation_pipeline.joblib`, `models/model_metadata.json`, `api/main.py`, `api/predictor.py`, `api/schemas.py`, `examples/sample_request.json`, `examples/sample_response.json` | **Terpenuhi** | 4 endpoint aktif (`/health`, `/model-info`, `/predict`, `/predict/batch`), lifespan singleton loader, validasi Pydantic lengkap. |
| **7** | **Bukti dukung** | 10% | `tests/test_api.py` (**15/15 PASS**), `docs/api_test_evidence.md` (+ **5 screenshot `/docs`** di `docs/screenshots/` mencakup 4/4 endpoint & error `422`, termasuk `05_model_info_200.jpg`), `docs/analisis_bisnis_strategi_promosi.md`, `docs/audit_rubrik_uas.md`, `examples/*.json` | **Sebagian (Menunggu Laporan Akhir & Log 0 Warning)** | **Bukti visual 4/4 endpoint sudah 100% lengkap.** Tinggal pembaruan log `pytest -v` 0 warning (Python >= 3.11) dan kompilasi `docs/laporan_akhir.md`/`.docx` (PIC: Afdila — Track 1). |
| **8** | **Sistematika presentasi** | 10% | `docs/Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx`, `docs/outline_presentasi.md`, `docs/charts/` (5 grafik 300 DPI) *(sudah di branch `origin/feat/presentation-review` commit `3298287`, menunggu merge ke `main`)* | **Terverifikasi di Branch (Tunggu Merge)** | **Hasil Review Role 4A:** Seluruh angka bisnis & strategi promosi 100% sinkron. Tinggal merge PR Track 2 ke `main` & koreksi minor jumlah screenshot (`4` → `5` bukti) + rincian `718` Rp 0 + `1` Rp 0,10 di Slide 3. |
| **9** | **Demonstrasi hasil proyek** | 10% | Server FastAPI & 4/4 endpoint terverifikasi siap demo (`05_model_info_200.jpg` sudah terintegrasi); `docs/skrip_live_demo.md` *(belum ikut ter-commit di `9c99791`)* | **Sebagian (Menunggu Skrip Demo & Gladi Resik)** | **Tindak lanjut (PIC: Hazel — Track 3 + Semua):** Commit & push `docs/skrip_live_demo.md` (pada commit `9c99791` baru 5 file PNG screenshot yang masuk) lalu jalankan gladi resik live demo `/docs`. |
| **—** | **Pengali Nilai Individu (Q&A Dosen)** | **× %** | `docs/qa_study_guide.md` *(sudah di branch `origin/feat/presentation-review` commit `3298287`, menunggu merge ke `main`)* | **Terverifikasi di Branch (Tunggu Gladi Resik)** | **Hasil Review Role 4A:** Angka kunci & 14 pertanyaan Q&A akurat (catatan minor: hapus typo `pu` sebelum `#` di baris 1 `qa_study_guide.md`). Lanjut simulasi Q&A 5 anggota. |

---

## 2. Checklist Akhir PRD Bab 10 (*Final Acceptance Criteria*)

- [x] Seluruh folder tersusun rapi (`api/`, `data/raw/`, `data/processed/`, `docs/`, `examples/`, `models/`, `notebooks/`, `tests/`).
- [x] Dataset mentah asli dan dataset olahan (`customers_rfm_clean.csv` — 2.194 pelanggan, 0 null, 0 duplikat) tersedia beserta `data/data_dictionary.md`.
- [x] Kedua notebook (`01_eda_preprocessing.ipynb` & `02_modeling_evaluation.ipynb`) memiliki output lengkap, 0 error, dan dilengkapi sel analisis Markdown. *(Disarankan verifikasi ulang `nbconvert --execute` oleh Tatag pada environment Python >= 3.11 sesuai `requirements.txt`.)*
- [x] File `models/segmentation_pipeline.joblib` dan `models/model_metadata.json` berhasil dimuat ulang oleh FastAPI tanpa error.
- [x] Layanan FastAPI siap dijalankan via `.\.venv\Scripts\uvicorn.exe api.main:app --reload` dan 4 endpoint telah terverifikasi fungsionalitasnya.
- [x] `.\.venv\Scripts\pytest.exe -v` lulus **100% (15/15 test case hijau)**.
- [ ] Bukti pendukung final lengkap di `docs/`:
  - [x] `tests/test_api.py` (Dea — 15/15 PASS)
  - [x] `docs/api_test_evidence.md` + 5 screenshot di `docs/screenshots/` mencakup 4/4 endpoint (`01`–`05`, termasuk `05_model_info_200.jpg`) *(tinggal pembaruan log `pytest -v` 0 warning dari Python >= 3.11)*
  - [x] `docs/analisis_bisnis_strategi_promosi.md` (Dea — bahan laporan)
  - [x] `docs/audit_rubrik_uas.md` (Dea — diperbarui 2 Jan 2027; menunggu merge Track 1–3 untuk penutupan 9/9 `[x]`)
  - [ ] `docs/skrip_live_demo.md` (Hazel — Track 3; belum ikut ter-commit pada `9c99791`)
  - [ ] `docs/laporan_akhir.md` & `docs/Laporan_Akhir_UAS_KCB_Kelompok4.docx` (Afdila — Track 1)
  - [x] `docs/outline_presentasi.md`, `docs/charts/` (5 grafik 300 DPI), & `docs/Presentasi_UAS_KCB_Kelompok4_XYZ_Print.pptx` (Tatag — Track 2, terverifikasi di `origin/feat/presentation-review`, menunggu merge ke `main`)
  - [x] `docs/qa_study_guide.md` (Tatag — Track 2, terverifikasi di `origin/feat/presentation-review`, menunggu merge ke `main`)
- [ ] Seluruh 5 anggota kelompok sudah mengikuti gladi resik presentasi, live demo `/docs`, dan menguasai 6 pertanyaan inti Q&A individu.

---

## 3. Temuan Minor QA & Rekomendasi Sinkronisasi Sebelum Pengumpulan Final

Sebagai hasil audit lintas artefak oleh Role 4A, berikut 5 catatan minor yang sebaiknya segera disinkronkan oleh tim sebelum finalisasi ke branch `main`:

1. **Sinkronisasi Status Proyek di `README.md` & PRD:**
   Header status di `README.md` (baris 8) dan `docs/PRD_UAS_KCB_Customer_Segmentation.md` (baris 19 & Bab 8) masih mencantumkan *"Siap masuk Tahap 4 (REST API FastAPI — Hazel)"*, padahal Tahap 4 sudah selesai diimplementasikan dan Tahap 5 bagian QA (`tests/test_api.py`, `api_test_evidence.md`, analisis bisnis, audit rubrik) telah selesai. Perbarui status saat PR Tahap 5 di-merge ke `main`.
2. **Keselarasan Contoh Response PRD Bab 5.4 vs Implementasi Aktual:**
   Contoh JSON di `PRD Bab 5.4` (baris 208–219) menggunakan contoh ilustratif awal (`cluster_id: 0` untuk VIP, tanpa field jarak centroid), sedangkan implementasi final yang sudah berjalan di `api/schemas.py` & `examples/sample_response.json` menggunakan **`cluster_id: 1`** untuk *VIP / B2B Loyal* serta menyertakan 2 field tambahan bernilai tambah tinggi: **`distance_to_centroid`** dan **`all_cluster_distances`**. Pastikan **Laporan Akhir** dan **Slide Presentasi** mengacu pada kontrak aktual (`examples/sample_response.json`).
3. **Versi Python untuk Instalasi `requirements.txt`:**
   File `requirements.txt` mengunci `annotated-doc==0.0.7` dan `scikit-learn==1.10.0` yang membutuhkan **Python >= 3.11**. Pada laptop dengan Python `3.10.x`, instalasi langsung dari `requirements.txt` akan berhenti pada `annotated-doc==0.0.7`, dan pemuatan `.joblib` di `scikit-learn 1.7.2` memunculkan `InconsistentVersionWarning` (meski prediksi 100% akurat). **Rekomendasi:** Gunakan laptop dengan **Python >= 3.11** (sesuai environment training) saat **Live Demo Presentasi** agar terminal server 100% bersih tanpa warning.
4. **Kerapian & Penamaan File di `docs/screenshots/`:**
   Selain 5 bukti resmi berformat seragam (`01_swagger_overview_health.jpg` s.d. `05_model_info_200.jpg`), saat ini terdapat 5 file PNG tambahan/duplikat (`health.png`, `model-info.png`, `prediction.png`, `predict-batch.png`, dan `FireShot Capture 001 ... .png`) dari commit `9c99791`. Sebelum pengumpulan final (Track 5 — Rifki), disarankan merapikan file duplikat agar folder `docs/screenshots/` bersih sesuai konvensi penamaan panduan, serta memastikan `docs/skrip_live_demo.md` telah di-commit oleh Hazel.
5. **Temuan Minor Review Branch Track 2 (`origin/feat/presentation-review` — Tatag):**
   - Di baris 1 `docs/qa_study_guide.md` terdapat typo 2 huruf `pu# Panduan Tanya Jawab...` (hapus `pu`).
   - Di `docs/outline_presentasi.md` masih tertulis `4 bukti uji Swagger UI /docs` (perbarui menjadi `5 bukti uji` setelah `05_model_info_200.jpg` masuk) dan pada Slide 3 tertulis `719 baris Rp 0` (perjelas menjadi `718 baris Rp 0 + 1 anomali Rp 0,10 = 719 baris dibuang`, agar konsisten dengan `qa_study_guide.md` dan `01_eda_preprocessing.ipynb`).

---

## 4. Checklist Audit Sinkronisasi Angka & Review Narasi Bisnis (Track 4)

Review silang terhadap seluruh angka kunci lintas artefak (**Notebook**, `models/model_metadata.json`, `docs/analisis_bisnis_strategi_promosi.md`, **Slide & Q&A Track 2 — Tatag** di `origin/feat/presentation-review`, serta kesiapan review **Laporan Akhir Track 1 — Afdila**):

| Item Verifikasi Kunci | Nilai Acuan Terverifikasi (Sumber Tunggal) | Laporan Akhir (Afdila) | Slide & Q&A (Tatag — `3298287`) |
| :--- | :--- | :---: | :---: |
| Pembersihan Data | `8.808` baris mentah → `7.898` baris valid, `5.545` faktur, `2.194` pelanggan unik | `[ ]` | `[x]` *(catatan minor Slide 3: 718 Rp 0 + 1 Rp 0,10)* |
| Periode & Total Omzet | 2 Mei 2024 – 31 Okt 2025; total omzet **Rp 909.042.082** (*Rp 909,04 juta*) | `[ ]` | `[x]` |
| Tantangan Bisnis (Bab 1) | `62,5%` pembeli 1x (`1.372` pelanggan); rentang belanja **Rp 2.000 – Rp 111,98 juta** | `[ ]` | `[x]` |
| Metrik Model K-Means (`k = 4`) | Silhouette `0,3493`, DBI `0,9264`, CH `1.503,59`, PCA 2D `89,83%` | `[ ]` | `[x]` |
| Efek Pareto VIP (Cluster 1) | **139 pelanggan (`6,3%`)** menghasilkan **Rp 485,54 juta (`53,4%` omzet)** | `[ ]` | `[x]` |
| 2 Segmen Teratas (Cluster 1 + 2) | **700 pelanggan (`31,9%`)** menghasilkan **Rp 740,88 juta (`81,5%` omzet)** | `[ ]` | `[x]` |
| Alokasi Anggaran & KPI (Bab 6) | VIP `35%`, Aktif Reguler `30%`, Baru/Potensial `20%`, Pasif/At-Risk `15%` | `[ ]` | `[x]` |
| Hasil QA API (`pytest`) | **15/15 PASS**, 0 warning (Python >= 3.11), latensi `< 200 ms`, `cluster_id: 1` untuk VIP | `[ ]` | `[x]` |
