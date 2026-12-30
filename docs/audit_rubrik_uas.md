# Audit Kepatuhan Rubrik UAS & Checklist Final Proyek (Kelompok 4)

- **Auditor QA:** Dea Ameliana Saputri (`250215011`) — *Role 4A: Business Analyst & QA Testing Lead*
- **Tanggal Audit:** 30 Desember 2026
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
| **7** | **Bukti dukung** | 10% | `tests/test_api.py` (**15/15 PASS**), `docs/api_test_evidence.md` (+ 4 screenshot `/docs` di `docs/screenshots/`), `docs/analisis_bisnis_strategi_promosi.md`, `docs/audit_rubrik_uas.md`, `examples/*.json` | **Sebagian (Menunggu Laporan Akhir)** | **Seluruh bukti QA (Dea) sudah 100% lengkap.** Tinggal kompilasi `docs/laporan_akhir.md`/`.docx` (PIC: Afdila). |
| **8** | **Sistematika presentasi** | 10% | *(Belum ada di repo)* | **Belum** | **Tindak lanjut (PIC: Tatag):** Buat `docs/outline_presentasi.md` & dek Slide Presentasi (10–12 slide). |
| **9** | **Demonstrasi hasil proyek** | 10% | Server FastAPI & endpoint terverifikasi siap demo | **Siap Demo (Belum Gladi Resik)** | **Tindak lanjut (PIC: Hazel + Semua):** Latihan skenario live demo `/docs` (`GET /model-info`, `POST /predict` VIP vs Pasif, dan error `422`). |
| **—** | **Pengali Nilai Individu (Q&A Dosen)** | **× %** | *(Belum ada `docs/qa_study_guide.md`)* | **Belum** | **Tindak lanjut (PIC: Tatag + Semua):** Susun `docs/qa_study_guide.md` & lakukan simulasi Q&A 6 pertanyaan inti bagi ke-5 anggota. |

---

## 2. Checklist Akhir PRD Bab 10 (*Final Acceptance Criteria*)

- [x] Seluruh folder tersusun rapi (`api/`, `data/raw/`, `data/processed/`, `docs/`, `examples/`, `models/`, `notebooks/`, `tests/`).
- [x] Dataset mentah asli dan dataset olahan (`customers_rfm_clean.csv` — 2.194 pelanggan, 0 null, 0 duplikat) tersedia beserta `data/data_dictionary.md`.
- [x] Kedua notebook (`01_eda_preprocessing.ipynb` & `02_modeling_evaluation.ipynb`) memiliki output lengkap, 0 error, dan dilengkapi sel analisis Markdown. *(Disarankan verifikasi ulang `nbconvert --execute` oleh Tatag pada environment Python >= 3.11 sesuai `requirements.txt`.)*
- [x] File `models/segmentation_pipeline.joblib` dan `models/model_metadata.json` berhasil dimuat ulang oleh FastAPI tanpa error.
- [x] Layanan FastAPI siap dijalankan via `.\.venv\Scripts\uvicorn.exe api.main:app --reload` dan 4 endpoint telah terverifikasi fungsionalitasnya.
- [x] `.\.venv\Scripts\pytest.exe -v` lulus **100% (15/15 test case hijau)**.
- [ ] Bukti pendukung final lengkap di `docs/`:
  - [x] `tests/test_api.py` (Dea)
  - [x] `docs/api_test_evidence.md` + 4 screenshot di `docs/screenshots/` (Dea — **100% selesai**)
  - [x] `docs/analisis_bisnis_strategi_promosi.md` (Dea — bahan laporan)
  - [x] `docs/audit_rubrik_uas.md` (Dea)
  - [ ] `docs/laporan_akhir.md` / `.docx` (Afdila)
  - [ ] `docs/outline_presentasi.md` & Slide Presentasi (Tatag)
  - [ ] `docs/qa_study_guide.md` (Tatag)
- [ ] Seluruh 5 anggota kelompok sudah mengikuti gladi resik presentasi, live demo `/docs`, dan menguasai 6 pertanyaan inti Q&A individu.

---

## 3. Temuan Minor QA & Rekomendasi Sinkronisasi Sebelum Pengumpulan Final

Sebagai hasil audit lintas artefak oleh Role 4A, berikut 3 catatan minor yang sebaiknya segera disinkronkan oleh tim sebelum finalisasi ke branch `main`:

1. **Sinkronisasi Status Proyek di `README.md` & PRD:**
   Header status di `README.md` (baris 8) dan `docs/PRD_UAS_KCB_Customer_Segmentation.md` (baris 19 & Bab 8) masih mencantumkan *"Siap masuk Tahap 4 (REST API FastAPI — Hazel)"*, padahal Tahap 4 sudah selesai diimplementasikan dan Tahap 5 bagian QA (`tests/test_api.py`, `api_test_evidence.md`, analisis bisnis, audit rubrik) telah selesai. Perbarui status saat PR Tahap 5 di-merge ke `main`.
2. **Keselarasan Contoh Response PRD Bab 5.4 vs Implementasi Aktual:**
   Contoh JSON di `PRD Bab 5.4` (baris 208–219) menggunakan contoh ilustratif awal (`cluster_id: 0` untuk VIP, tanpa field jarak centroid), sedangkan implementasi final yang sudah berjalan di `api/schemas.py` & `examples/sample_response.json` menggunakan **`cluster_id: 1`** untuk *VIP / B2B Loyal* serta menyertakan 2 field tambahan bernilai tambah tinggi: **`distance_to_centroid`** dan **`all_cluster_distances`**. Pastikan **Laporan Akhir** dan **Slide Presentasi** mengacu pada kontrak aktual (`examples/sample_response.json`).
3. **Versi Python untuk Instalasi `requirements.txt`:**
   File `requirements.txt` mengunci `annotated-doc==0.0.7` dan `scikit-learn==1.10.0` yang membutuhkan **Python >= 3.11**. Pada laptop dengan Python `3.10.x`, instalasi langsung dari `requirements.txt` akan berhenti pada `annotated-doc==0.0.7`, dan pemuatan `.joblib` di `scikit-learn 1.7.2` memunculkan `InconsistentVersionWarning` (meski prediksi 100% akurat). **Rekomendasi:** Gunakan laptop dengan **Python >= 3.11** (sesuai environment training) saat **Live Demo Presentasi** agar terminal server 100% bersih tanpa warning.
