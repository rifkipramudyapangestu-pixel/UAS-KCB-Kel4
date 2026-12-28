# Project UAS Kecerdasan Buatan — Segmentasi Pelanggan UMKM Percetakan (Kelompok 4)

Solusi **Machine Learning End-to-End (Unsupervised Learning — Customer Segmentation berbasis RFM)** untuk UMKM Percetakan Digital (*XYZ Print*) yang mencakup eksplorasi data, pembersihan & rekayasa fitur, pemodelan & optimasi clustering, serialisasi pipeline (`.joblib`), hingga layanan **REST API berbasis FastAPI** yang dapat diuji langsung melalui Swagger UI (`/docs`).

- **Mata Kuliah:** Kecerdasan Buatan (Semester 3 — D4 Teknologi Rekayasa Perangkat Lunak)
- **Institusi:** Politeknik Negeri Cilacap
- **Dosen Pengampu:** Adlan Nugroho, S.Kom., M.T.I.
- **Status Proyek:** Tahap 1, Tahap 2, Tahap 3A (EDA & Cleaning), dan Tahap 3B (Modeling & Export `.joblib`) **Selesai** → Siap masuk **Tahap 4 (REST API FastAPI — Hazel)** & **Tahap 5 (QA & Dokumentasi — Dea, Tatag, Afdila)**
- **Acuan Tugas:** [CBL_AI_2026_TRPL.docx](CBL_AI_2026_TRPL.docx)
- **Panduan Pengerjaan Step-by-Step & Referensi Kode:** [Implementation_Plan_UAS_KCB.docx](Implementation_Plan_UAS_KCB.docx)
- **Dokumen PRD (Persyaratan, Kontrak Data/API & Pembagian Tugas):**
  - Versi Markdown (GitHub): [docs/PRD_UAS_KCB_Customer_Segmentation.md](docs/PRD_UAS_KCB_Customer_Segmentation.md)
  - Versi Word: [docs/PRD_UAS_KCB_Customer_Segmentation.docx](docs/PRD_UAS_KCB_Customer_Segmentation.docx)

---

## Anggota Kelompok 4

| No | Nama Anggota | NIM | Peran di Project UAS KCB | Branch Git |
| :-: | :--- | :---: | :--- | :--- |
| 1 | Rifki Pramudya Pangestu | `250215028` | Project Manager, System Analyst & ML Modeling Lead (Role 2) | `feat/modeling-clustering` |
| 2 | Afdila Dwiyani | `250215001` | Data Engineer, EDA Lead & Documentation Officer (Role 1) | `feat/eda-preprocessing` |
| 3 | Hazel Ransy Krishna | `250215018` | Backend & FastAPI Model Serving Engineer (Role 3) | `feat/fastapi-serving` |
| 4 | Dea Ameliana Saputri | `250215011` | Business Analyst & QA Testing Lead (Role 4A) | `feat/tests-qa` |
| 5 | Tatag Wildan Baihaqy | `250215031` | Data Visualization, Presentation Designer & Code Reviewer (Role 4B) | `feat/presentation-review` |

---

## Dataset Resmi

- **Judul:** *Transaction History Dataset of a Digital Printing MSME (XYZ Print): May 2024 – October 2025*
- **Penulis / Sumber:** Erna Erviana (2026) — Zenodo (`DOI: 10.5281/zenodo.20790646`)
- **Lokasi File Mentah:** `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv`
- **Periode Data Aktual:** 2 Mei 2024 – 31 Oktober 2025 (8.808 baris mentah → 7.898 baris valid, 5.545 faktur, 2.194 pelanggan unik, omzet Rp 909,04 juta)
- **Kamus Data Lengkap:** [data/data_dictionary.md](data/data_dictionary.md)

---

## Struktur Direktori Proyek

```text
Project UAS KCB/
├── api/                        # Layanan REST API FastAPI (schemas, predictor, main)
├── data/
│   ├── raw/                    # Dataset transaksi mentah asli (jangan diubah)
│   ├── processed/              # Dataset RFM bersih hasil preprocessing
│   └── data_dictionary.md      # Sumber data, kamus atribut, & audit kualitas data
├── docs/                       # PRD (.md & .docx), laporan akhir, slide, bukti uji API, panduan Q&A
├── examples/                   # Contoh payload request & response JSON
├── models/                     # Artefak model terlatih (.joblib) & metadata segmen (.json)
├── notebooks/                  # Jupyter Notebook EDA, cleaning, modeling, & evaluasi
├── tests/                      # Pengujian otomatis endpoint FastAPI (pytest + httpx)
├── requirements.txt            # Daftar dependensi Python terkunci
└── README.md                   # Panduan ringkas repositori
```

---

## Panduan Setup Cepat (Untuk Setiap Anggota Kelompok)

Jalankan perintah berikut di Windows PowerShell pada folder root proyek setelah `git clone` atau `git pull`:

```powershell
# 1. Buat virtual environment lokal (tidak di-push ke GitHub)
python -m venv .venv

# 2. Instal seluruh dependensi proyek
.\.venv\Scripts\pip.exe install -r requirements.txt

# 3. Verifikasi instalasi paket inti
.\.venv\Scripts\python.exe -c "import pandas, sklearn, joblib, fastapi, pytest; print('Environment siap!')"
```

### Menjalankan Layanan REST API *(setelah Tahap 4 selesai)*

```powershell
.\.venv\Scripts\uvicorn.exe api.main:app --reload
```

Buka dokumentasi interaktif Swagger UI di browser: **http://127.0.0.1:8000/docs**

### Menjalankan Pengujian Otomatis *(setelah Tahap 5 selesai)*

```powershell
.\.venv\Scripts\pytest.exe -v
```

---

## Alur Kerja Kolaborasi Git (Ringkasan)

1. **Jangan bekerja langsung di branch `main`.** Buat branch fitur sesuai peran masing-masing (`feat/eda-preprocessing`, `feat/modeling-clustering`, `feat/fastapi-serving`, `feat/tests-qa`, `feat/presentation-review`).
2. **Jangan pernah commit folder `.venv/`** (sudah diabaikan oleh `.gitignore`).
3. Selalu lakukan `git pull origin main` sebelum mulai bekerja dan gunakan **Pull Request** untuk menggabungkan ke `main`.
4. Baca aturan lengkap pembagian tugas, kontrak data/API, dan *Definition of Done* di [docs/PRD_UAS_KCB_Customer_Segmentation.md](docs/PRD_UAS_KCB_Customer_Segmentation.md).
