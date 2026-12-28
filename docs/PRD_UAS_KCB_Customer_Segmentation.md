# Product Requirements Document (PRD)
## Sistem Segmentasi Pelanggan UMKM Percetakan Digital (*XYZ Print*) Berbasis RFM Clustering & FastAPI

---

## 1. Informasi Dokumen & Ringkasan Eksekutif

| Atribut | Detail |
| :--- | :--- |
| **Nama Proyek / Produk** | Sistem Segmentasi Pelanggan UMKM Percetakan Digital (*XYZ Print*) |
| **Versi Dokumen** | `v1.0` — Baseline Resmi Kelompok 4 |
| **Tanggal Penyusunan** | 27 Desember 2026 |
| **Mata Kuliah / Prodi** | Kecerdasan Buatan (3 SKS, Semester 3) — D4 Teknologi Rekayasa Perangkat Lunak |
| **Institusi** | Politeknik Negeri Cilacap — Jurusan Komputer dan Bisnis |
| **Dosen Pengampu** | Adlan Nugroho, S.Kom., M.T.I. |
| **Acuan Penugasan** | `CBL_AI_2026_TRPL.docx` (Case Based Learning — Minggu 9 s.d. 15) |
| **Repositori GitHub** | `https://github.com/rifkipramudyapangestu-pixel/UAS-KCB-Kel4.git` |
| **Dataset Resmi** | *Transaction History Dataset of a Digital Printing MSME (XYZ Print): May 2024 – October 2025* (Zenodo DOI: `10.5281/zenodo.20790646`) |
| **Status Saat Ini** | **Tahap 1, 2, 3A (EDA & Cleaning), & 3B (Modeling & Export `.joblib`) Selesai** → Siap masuk **Tahap 4 (REST API FastAPI — Hazel)** & **Tahap 5 (QA & Dokumentasi)** |

### 1.1 Ringkasan Eksekutif
Proyek ini bertujuan merancang, melatih, mengevaluasi, dan menyediakan layanan **Machine Learning end-to-end** berbasis **Unsupervised Learning (Clustering RFM)** untuk mengelompokkan pelanggan UMKM percetakan digital (*XYZ Print*) ke dalam segmen perilaku belanja yang jelas dan dapat ditindaklanjuti. Model terlatih tidak berhenti di Jupyter Notebook, melainkan diserialisasi dalam format `.joblib` dan disajikan sebagai layanan **REST API menggunakan FastAPI** yang dapat menerima data pelanggan baru dan mengembalikan hasil klaster beserta rekomendasi strategi promosi secara otomatis melalui dokumentasi interaktif `/docs`.

---

## 2. Latar Belakang, Perumusan Masalah, & Penyelarasan Rubrik UAS

### 2.1 Masalah Bisnis Nyata (Problem Statement)
Berdasarkan hasil audit awal terhadap **8.808 baris transaksi** (5.547 faktur, 2.194 pelanggan unik) milik UMKM percetakan digital *XYZ Print* selama 18 bulan (**2 Mei 2024 – 31 Oktober 2025**):
1. **Ketimpangan nilai pelanggan sangat tinggi:** Nilai belanja pelanggan (Monetary) bervariasi ekstrem dari **Rp 2.000** (pelanggan cetak satuan) hingga **Rp 111.979.100** (pelanggan B2B/korporat), dengan median hanya Rp 120.000.
2. **Tingkat retensi perlu dioptimalkan:** Sebanyak **62,5% pelanggan (1.372 orang)** baru bertransaksi satu kali (`Frequency = 1`), sementara hanya **37,5% (822 orang)** yang melakukan pembelian berulang (*repeat order*).
3. **Promosi seragam tidak efisien:** Tanpa pemetaan segmen pelanggan secara objektif, pemilik UMKM cenderung memberikan diskon yang sama ke semua pelanggan—berisiko menggerus margin pada pelanggan B2B loyal dan gagal mengaktifkan kembali pelanggan lama yang mulai pasif (*at-risk*).

### 2.2 Justifikasi Pendekatan Machine Learning
- **Pendekatan Terpilih:** **Unsupervised Learning — Clustering berbasis RFM** (*Recency, Frequency, Monetary*).
- **Mengapa Unsupervised Learning?** Dataset transaksi tidak memiliki label kelas segmen bawaan (*ground truth*). Pengelompokan berbasis algoritma clustering (seperti K-Means, Agglomerative Clustering, dan DBSCAN) mampu menemukan batas segmen secara objektif berdasarkan kemiripan jarak multivariat pola belanja, bukan batas skor manual yang subjektif.
- **Mengapa RFM?** Metode standar industri ritel/UMKM yang langsung menerjemahkan log transaksi ke 3 dimensi perilaku utama: seberapa baru bertransaksi (*Recency*), seberapa sering (*Frequency*), dan seberapa besar nilainya dalam Rupiah (*Monetary*).

### 2.3 Pemetaan PRD terhadap Rubrik Penilaian `CBL_AI_2026_TRPL.docx`

> **Rumus Nilai Akhir Mahasiswa (Wajib Dipahami Seluruh Anggota):**
> $$\text{Nilai UAS} = \text{Nilai Kelompok} \times \text{Persentase Nilai Individu}$$
> Nilai individu ditentukan melalui **sesi tanya jawab individu bersama dosen**. Artinya, sebagus apa pun proyek kelompok, nilai mahasiswa tetap bergantung pada penguasaan pribadi terhadap seluruh alur proyek.

| No | Aspek Penilaian Kelompok (`CBL_AI_2026_TRPL.docx`) | Bobot | Artefak / Fitur PRD yang Memenuhi | PIC Utama |
| :-: | :--- | :-: | :--- | :--- |
| 1 | Identifikasi dan perumusan masalah | 10% | Bab 2 PRD, Bagian 1 Notebook, Bab 1 Laporan | Afdila & Dea |
| 2 | Pengumpulan dan eksplorasi data (EDA) | 10% | `data/raw/*`, `data/data_dictionary.md`, Notebook Bagian EDA & visualisasi | Afdila |
| 3 | Preprocessing dan persiapan data | 10% | Cleaning missing/duplikat/Rp 0/anomali, ekstraksi kategori + encoding, `log1p` + `StandardScaler`, `data/processed/customers_rfm_clean.csv` | Afdila |
| 4 | Pembangunan model ML | 10% | Komparasi K-Means, Agglomerative, & DBSCAN di Notebook | Rifki |
| 5 | Evaluasi dan optimasi model | 10% | Elbow, Silhouette Score, Davies-Bouldin, Calinski-Harabasz, Hyperparameter Tuning, PCA 2D, interpretasi bisnis | Rifki & Dea |
| 6 | Integrasi pipeline dan REST API | 10% | `models/segmentation_pipeline.joblib`, `models/model_metadata.json`, `api/*` (FastAPI `/docs`) | Rifki & Hazel |
| 7 | Bukti dukung | 10% | Struktur repo lengkap, raw + processed CSV, `.ipynb`, `.joblib`, JSON sample, hasil `pytest`, `docs/api_test_evidence.md`, laporan | Dea & Afdila |
| 8 | Sistematika presentasi | 10% | `docs/outline_presentasi.md`, dek slide terstruktur & visualisasi rapi | Tatag + Semua |
| 9 | Demonstrasi hasil proyek | 10% | Live demo Swagger UI `/docs` + penjelasan hasil clustering | Hazel + Semua |
| — | **Pengali Nilai Individu (Q&A Dosen)** | **× %** | `docs/qa_study_guide.md` + sesi simulasi Q&A wajib tim | **Semua Anggota** |

*(Catatan: pada tabel asli dokumen soal, penomoran baris melompat dari 8 ke 10 dengan bobot masing-masing 10% hingga total 100%; seluruh 9 komponen tercakup penuh dalam PRD ini).*

---

## 3. Ruang Lingkup Produk & Persona Pengguna

### 3.1 In-Scope (Wajib Dikerjakan)
1. Dokumentasi sumber data resmi dan kamus atribut (`data/data_dictionary.md`).
2. Eksplorasi data (EDA), pembersihan menyeluruh, ekstraksi fitur RFM & kategori produk dominan, serta penyimpanan dataset olahan (`data/processed/customers_rfm_clean.csv`).
3. Eksperimen minimal 3 algoritma clustering (**K-Means**, **Agglomerative Clustering**, **DBSCAN**), optimasi hyperparameter, evaluasi metrik internal, visualisasi 2D PCA, dan profil segmen bisnis percetakan.
4. Serialisasi pipeline terlatih (`models/segmentation_pipeline.joblib`) dan metadata pemetaan klaster (`models/model_metadata.json`).
5. Layanan REST API FastAPI (`GET /health`, `GET /model-info`, `POST /predict`, `POST /predict/batch`) dengan validasi Pydantic dan dokumentasi interaktif `/docs`.
6. Pengujian otomatis (`tests/test_api.py`), contoh request/response JSON (`examples/`), bukti pengujian (`docs/api_test_evidence.md`), laporan akhir, slide presentasi, dan panduan Q&A individu.

### 3.2 Out-of-Scope (Tidak Dikerjakan di Versi Ini)
- Pembangunan antarmuka web frontend terpisah (dikecualikan secara eksplisit di soal halaman 1–2; cukup Swagger UI `/docs`).
- Integrasi langsung ke mesin kasir/POS toko atau database SQL produksi.
- Sistem autentikasi pengguna (JWT/OAuth) dan deployment ke server cloud berbayar.

### 3.3 Persona Pengguna
1. **Pemilik UMKM (*XYZ Print*):** Membutuhkan gambaran cepat segmen pelanggan (VIP/B2B, Reguler, Baru, Pasif) untuk mengalokasikan anggaran promosi secara efisien.
2. **Admin / Tim Marketing:** Menggunakan endpoint API untuk mengklasifikasikan pelanggan baru atau daftar pelanggan bulanan secara batch guna menentukan pesan promo (diskon cetak banner B2B, voucher repeat order, atau pesan *win-back*).
3. **Evaluator Akademik (Dosen Pengampu):** Memeriksa keaslian data, kualitas pipeline ML, reproduktibilitas notebook & kode, pengujian API di `/docs`, serta pemahaman teknis tiap mahasiswa.

---

## 4. Spesifikasi Dataset & Kontrak Data

### 4.1 Identitas Dataset Terpilih
- **File Mentah:** `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv` (619.140 bytes, 8.808 baris, 8 kolom; nama file distandarkan ke ASCII tanpa mengubah 1 byte pun isi data).
- **Sumber Resmi:** Erna Erviana (2026), *Transaction History Dataset of a Digital Printing MSME (XYZ Print): May 2024 – October 2025*, Zenodo — `https://doi.org/10.5281/zenodo.20790646`.
- **Aturan Immutability:** File di `data/raw/` **dilarang diubah isinya**. Riwayat koreksi nama file awal (`2025–2026`) ke periode aktual (`2024-05-02` s.d. `2025-10-31`) sudah didokumentasikan secara transparan di `data/data_dictionary.md`.

### 4.2 Aturan Data Cleaning Wajib (Diterapkan di Notebook)
1. **Hapus kolom sampah `Unnamed: 7`** (8.782 missing values / 99,70%; hanya 26 tanda `'v'`).
2. **Hapus duplikat persis** (`drop_duplicates()` → menghapus 191 baris identik).
3. **Konversi `Transaction At` ke `datetime`** dan bersihkan spasi pada `Customer Code` & `Item Name` (`str.strip()`).
4. **Tangani transaksi Rp 0 (719 baris):** Didominasi item bonus/aksesoris gratis (`MATA AYAM` 671 baris, `JASA DESAIN` gratis 16 baris). Filter baris `Item Price Amount > 0` untuk perhitungan Monetary agar tidak mendistorsi nilai transaksi.
5. **Filter anomali harga input:** Buang baris dengan `Item Price Amount < 1000` (menangkap anomali nyata `SI25040251` — `BROSUR GLOSSY` seharga Rp 0,1, sambil tetap mempertahankan `CUTTING STIKER (SCOTLET)` yang valid di Rp 65–87/cm² dengan subtotal Rp 36.400–160.000).
6. **Audit kode pelanggan non-standar:** Dokumentasikan 6 baris berkode `TR` dan `T-R` secara eksplisit beserta keputusan penanganannya (dipertahankan sebagai kode pelanggan valid atau digabungkan setelah verifikasi).
7. **Tangani Outlier B2B tanpa membuang pelanggan VIP:** Gunakan transformasi `np.log1p` diikuti `StandardScaler` di dalam `scikit-learn Pipeline` (tampilkan analisis boxplot/IQR sebelum dan sesudah transformasi).

### 4.3 Kontrak Dataset Olahan (`data/processed/customers_rfm_clean.csv`)
File ini menjadi **kontrak serah terima (*handoff*) dari Role 1 ke Role 2**. Granularitas: **1 baris = 1 pelanggan unik**.

| Kolom | Tipe | Aturan Validasi | Deskripsi |
| :--- | :--- | :--- | :--- |
| `customer_code` | `str` | Unik, tidak null | ID pelanggan (`P####`, dll.) |
| `recency_days` | `int` | `>= 1`, tidak null | Selisih hari dari transaksi terakhir ke `snapshot_date` (`2025-11-01`) |
| `frequency` | `int` | `>= 1`, tidak null | Jumlah faktur unik (`Invoice Code`) per pelanggan |
| `monetary_idr` | `float` | `> 0`, tidak null | Total nilai belanja pelanggan dalam Rupiah (IDR) |
| `avg_order_value_idr` | `float` | `> 0`, tidak null | Rata-rata nilai belanja per faktur (`monetary_idr / frequency`) |
| `total_items_lines` | `int` | `>= 1`, tidak null | Total baris item yang pernah dipesan |
| `dominant_category` | `str` | 1 dari 8 kategori baku, tidak null | Kategori produk dominan hasil ekstraksi `Item Name` (`Banner & Large Format`, `Stiker & Label`, `Cetak Dokumen & Kertas A3`, `Jasa Desain`, `Finishing & Aksesoris`, `Merchandise & Stempel`, `Foto, Kanvas & Akrilik`, `Lainnya`) |

---

## 5. Arsitektur Sistem & Spesifikasi Teknis

### 5.1 Arsitektur End-to-End

```mermaid
flowchart LR
    RAW["data/raw/<br/>Transaksi XYZ Print<br/>(8.808 baris)"] --> P1["Role 1: EDA & Cleaning<br/>notebooks/01_eda_preprocessing.ipynb"]
    P1 --> PROC["data/processed/<br/>customers_rfm_clean.csv<br/>(~2.194 pelanggan)"]
    PROC --> P2["Role 2: Modeling & Tuning<br/>notebooks/02_modeling_evaluation.ipynb"]
    P2 --> ART1["models/<br/>segmentation_pipeline.joblib"]
    P2 --> ART2["models/<br/>model_metadata.json"]
    ART1 --> API["Role 3: FastAPI Service<br/>api/main.py + predictor.py + schemas.py"]
    ART2 --> API
    API --> DOCS["Swagger UI (/docs)<br/>POST /predict & /predict/batch"]
    API --> QA["Role 4: Automated Test<br/>tests/test_api.py (pytest)"]
```

### 5.2 Persyaratan Pemodelan Machine Learning (Functional Requirements — ML)
- **FR-ML-01 (Preprocessing Pipeline):** Seluruh transformasi fitur numerik RFM (`recency_days`, `frequency`, `monetary_idr`) wajib dibungkus di dalam `sklearn.pipeline.Pipeline` yang 100% *pickle-safe* (`ColumnTransformer` dengan `FunctionTransformer(np.log1p)` khusus `frequency` & `monetary_idr`, `recency_days` passthrough + `StandardScaler()` — terbukti mengungguli `log1p` seluruh fitur pada Eksperimen Tahap 3B) agar inference di API 100% identik dengan saat training.
- **FR-ML-02 (Eksperimen Encoding Kategorikal):** Untuk memenuhi butir *encoding* pada rubrik soal (hal. 3), lakukan eksperimen perbandingan antara:
  - **Skenario A (RFM Murni):** 3 fitur (`recency_days`, `frequency`, `monetary_idr`), vs
  - **Skenario B (RFM + `OneHotEncoder(dominant_category)`):** menggunakan `ColumnTransformer`.  
  Pilih skenario terbaik secara objektif berdasarkan **Silhouette Score** dan kemudahan input API, lalu dokumentasikan alasan teknisnya di notebook dan laporan.
- **FR-ML-03 (Perbandingan Algoritma):** Wajib membandingkan minimal 3 algoritma dengan `random_state=42`:
  1. **K-Means** (kandidat utama karena mendukung `.predict()` langsung untuk data baru di FastAPI),
  2. **Agglomerative Clustering** (Ward linkage),
  3. **DBSCAN** (uji sensitivitas `eps` & `min_samples` untuk deteksi anomali/outlier).
- **FR-ML-04 (Evaluasi & Hyperparameter Tuning):**
  - Uji rentang `k = 2` hingga `k = 8` untuk K-Means.
  - Evaluasi menggunakan **Elbow Method (Inertia)**, **Silhouette Score** (makin tinggi makin baik), **Davies-Bouldin Index** (makin rendah makin baik), dan **Calinski-Harabasz Index** (makin tinggi makin baik).
  - Pilih jumlah klaster optimal (target praktis bisnis: **`k = 3` atau `k = 4`** yang menyeimbangkan Silhouette Score kuat dan keterbacaan segmen bisnis).
- **FR-ML-05 (Visualisasi & Profiling Bisnis):**
  - Wajib menyertakan proyeksi **PCA 2D** dengan pewarnaan label klaster serta analisis distribusi tiap klaster dalam skala asli (hari, jumlah faktur, Rupiah) dan dominasi kategori produknya.
  - Petakan tiap ID klaster ke nama segmen bisnis & rekomendasi strategi promosi spesifik UMKM percetakan (contoh: *VIP / B2B Loyal*, *Pelanggan Aktif Reguler*, *Pelanggan Baru / Potensial*, *Pelanggan Pasif / At-Risk*).
- **FR-ML-06 (Serialisasi & Uji Muat Ulang):** Simpan pipeline terbaik ke `models/segmentation_pipeline.joblib` dan metadata ke `models/model_metadata.json`, lalu jalankan pengujian `joblib.load()` + prediksi sampel langsung di sel akhir notebook.

### 5.3 Kontrak Artefak Model (`models/model_metadata.json`)
Role 2 **wajib** menghasilkan JSON dengan skema berikut agar Role 3 dapat langsung memuatnya di FastAPI tanpa perubahan kode:

```json
{
  "model_name": "KMeans RFM Customer Segmentation — UMKM XYZ Print",
  "model_version": "1.0.0",
  "trained_at": "2026-12-28T10:00:00+07:00",
  "dataset_source": "Zenodo DOI: 10.5281/zenodo.20790646 (May 2024 - Oct 2025)",
  "feature_columns": ["recency_days", "frequency", "monetary_idr"],
  "n_clusters": 4,
  "metrics": {
    "silhouette_score": 0.3493,
    "davies_bouldin_index": 0.9264,
    "calinski_harabasz_score": 1503.59,
    "pca_2d_explained_variance_pct": 89.83
  },
  "clusters": {
    "0": {
      "segment_name": "VIP / B2B Loyal",
      "description": "Pelanggan dengan frekuensi order tinggi, belanja besar, dan baru bertransaksi.",
      "recommended_action": "Berikan harga grosir bertingkat, prioritas antrean cetak, dan akun PIC khusus.",
      "centroid_summary": {
        "median_recency_days": 22,
        "median_frequency": 9,
        "median_monetary_idr": 2450000
      }
    }
  }
}
```
*(Angka metrik & centroid di atas adalah contoh kontrak skema; nilai aktual diisi otomatis oleh notebook Role 2 saat training selesai).*

### 5.4 Spesifikasi REST API FastAPI (Functional Requirements — API)

| Endpoint | Method | Fungsi | Kode Respons |
| :--- | :---: | :--- | :---: |
| `/health` | `GET` | Cek status layanan & kesiapan model terlatih | `200 OK` |
| `/model-info` | `GET` | Mengembalikan metadata model, fitur, metrik evaluasi, & daftar segmen | `200 OK` |
| `/predict` | `POST` | Memprediksi segmen 1 pelanggan baru dari input RFM | `200 OK`, `422 Unprocessable Entity` |
| `/predict/batch` | `POST` | Memprediksi segmen banyak pelanggan sekaligus (1–500 item) | `200 OK`, `422 Unprocessable Entity` |

#### Kontrak `POST /predict`
- **Validasi Input (Pydantic):**
  - `recency_days`: `int`, wajib `>= 0` (hari sejak transaksi terakhir).
  - `frequency`: `int`, wajib `>= 1` (jumlah total faktur transaksi).
  - `monetary_idr`: `float`, wajib `> 0` (total belanja kumulatif dalam Rupiah).
- **Contoh Request JSON (`examples/sample_request.json`):**
```json
{
  "recency_days": 14,
  "frequency": 8,
  "monetary_idr": 1850000
}
```
- **Contoh Response JSON (`examples/sample_response.json`):**
```json
{
  "cluster_id": 0,
  "segment_name": "VIP / B2B Loyal",
  "description": "Pelanggan dengan frekuensi order tinggi, belanja besar, dan baru bertransaksi.",
  "recommended_action": "Berikan harga grosir bertingkat, prioritas antrean cetak, dan akun PIC khusus.",
  "input_features": {
    "recency_days": 14,
    "frequency": 8,
    "monetary_idr": 1850000.0
  },
  "model_version": "1.0.0"
}
```

### 5.5 Non-Functional Requirements (NFR)
1. **Reproduktibilitas:** Seluruh eksperimen memakai `random_state=42` dan berjalan bersih di `.venv` dari `requirements.txt`.
2. **Performa API:** Waktu respons `/predict` < 200 ms pada mesin lokal; model dimuat sekali saat startup aplikasi (*lifespan/singleton*), bukan di setiap request.
3. **Kualitas Pengujian:** Minimal 6 kasus uji otomatis di `tests/test_api.py` (health check, model-info, predict valid, predict batch valid, input negatif/nol → `422`, field hilang → `422`) dan semuanya **100% PASS**.
4. **Keterbacaan Akademis:** Setiap sel kode di Jupyter Notebook diikuti sel Markdown analisis naratif yang menjelaskan makna hasil, bukan sekadar output tabel/grafik.

---

## 6. Pembagian Tugas Kelompok 4 (5 Anggota & Matriks RACI)

Pembagian tugas disusun untuk **5 anggota Kelompok 4** dengan menyelaraskan keahlian inti masing-masing anggota agar pekerjaan berjalan **paralel**, beban seimbang, minim konflik file di Git, dan terintegrasi melalui kontrak data serta API yang jelas.

### 6.1 Susunan Resmi Anggota Kelompok 4

| Role | Nama Anggota | NIM | Keahlian Dasar Tim | Peran di Project UAS KCB | Git Branch Khusus |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **Role 1** | **Afdila Dwiyani** | `250215001` | Researcher (UX & Data) & Documentation Officer | **Data Engineer, EDA Lead & Documentation Officer** | `feat/eda-preprocessing` |
| **Role 2** | **Rifki Pramudya Pangestu** | `250215028` | Project Manager & System Analyst | **Project Manager, System Analyst & ML Modeling Lead** | `feat/modeling-clustering` |
| **Role 3** | **Hazel Ransy Krishna** | `250215018` | Backend Developer (API & Cloud DB) & Mobile Dev | **Backend & FastAPI Model Serving Engineer** | `feat/fastapi-serving` |
| **Role 4A** | **Dea Ameliana Saputri** | `250215011` | Business Analyst & Quality Assurance (QA Tester) | **Business Analyst & QA Testing Lead** | `feat/tests-qa` |
| **Role 4B** | **Tatag Wildan Baihaqy** | `250215031` | UI/UX Designer & Frontend Web Dev (Reviewer) | **Data Visualization, Presentation Designer & Code Reviewer** | `feat/presentation-review` |

### 6.2 Detail Tanggung Jawab & Deliverable per Anggota

#### Role 1 — Afdila Dwiyani (`250215001`) · *Data Engineer, EDA Lead & Documentation Officer*
- **File yang dimiliki:** `data/data_dictionary.md`, `notebooks/01_eda_preprocessing.ipynb`, `data/processed/customers_rfm_clean.csv`, `docs/laporan_akhir.md` (koordinator penyusunan).
- **Tugas Konkret:**
  1. Memverifikasi konsistensi dataset mentah di `data/raw/` dan menuntaskan `data/data_dictionary.md` pada Tahap 2.
  2. Membangun `notebooks/01_eda_preprocessing.ipynb`: tren transaksi bulanan (Mei 2024 – Okt 2025), 10 produk terlaris, audit 7 anomali data kotor, ekstraksi 8 kategori produk dari `Item Name`, agregasi RFM (IDR), dan analisis outlier/skewness.
  3. Mengekspor `data/processed/customers_rfm_clean.csv` yang lolos validasi **0 null, 0 duplikat** (*Handoff Gate 1*).
  4. Mengoordinasikan penyusunan **Laporan Akhir** (menggabungkan input teknis dari Rifki, Hazel, Dea, dan Tatag agar runtut & konsisten dengan rubrik).

#### Role 2 — Rifki Pramudya Pangestu (`250215028`) · *Project Manager, System Analyst & ML Modeling Lead*
- **File yang dimiliki:** `notebooks/02_modeling_evaluation.ipynb`, `models/segmentation_pipeline.joblib`, `models/model_metadata.json`, pengelolaan branch `main` & PR.
- **Tugas Konkret:**
  1. Memimpin koordinasi timeline Kelompok 4, review & merge Pull Request ke `main`, serta menjaga keselarasan arsitektur end-to-end (data → model → API).
  2. Membaca `data/processed/customers_rfm_clean.csv` dan membangun `Pipeline(log1p + StandardScaler)` + eksperimen perbandingan fitur Skenario A (RFM murni) vs Skenario B (RFM + `OneHotEncoder(dominant_category)`).
  3. Melatih & membandingkan **K-Means**, **Agglomerative Clustering**, dan **DBSCAN**, serta menjalankan hyperparameter tuning `k = 2..8` (Elbow, Silhouette, Davies-Bouldin, Calinski-Harabasz).
  4. Membuat proyeksi **PCA 2D** dan tabel statistik centroid skala asli per klaster (bersama Dea untuk penamaan segmen bisnis).
  5. Mengekspor `models/segmentation_pipeline.joblib` dan `models/model_metadata.json` sesuai kontrak Bab 5.3, lalu menguji `joblib.load()` (*Handoff Gate 2*).

#### Role 3 — Hazel Ransy Krishna (`250215018`) · *Backend & FastAPI Model Serving Engineer*
- **File yang dimiliki:** `api/__init__.py`, `api/schemas.py`, `api/predictor.py`, `api/main.py`, `examples/sample_request.json`, `examples/sample_response.json`.
- **Tugas Konkret:**
  1. *(Dapat mulai paralel sejak awal!)* Membangun modul `api/` dan skema validasi Pydantic (`api/schemas.py`) dengan batasan nilai & contoh payload Rupiah untuk Swagger UI `/docs`.
  2. Membangun `api/predictor.py` untuk memuat `segmentation_pipeline.joblib` dan `model_metadata.json` saat startup aplikasi (*lifespan*).
  3. Mengimplementasikan 4 endpoint (`GET /health`, `GET /model-info`, `POST /predict`, `POST /predict/batch`) di `api/main.py`.
  4. Menyimpan contoh JSON nyata di `examples/sample_request.json` & `examples/sample_response.json` (*Handoff Gate 3*) serta memimpin **Live Demo `/docs`** saat presentasi.

#### Role 4A — Dea Ameliana Saputri (`250215011`) · *Business Analyst & QA Testing Lead*
- **File yang dimiliki:** `tests/test_api.py`, `docs/api_test_evidence.md`, bagian analisis bisnis & strategi promosi di laporan/metadata.
- **Tugas Konkret:**
  1. Menyusun analisis kebutuhan bisnis *XYZ Print* dan menerjemahkan profil klaster (hasil Rifki) menjadi penamaan segmen bisnis & rekomendasi promosi UMKM yang konkret untuk dimasukkan ke `model_metadata.json` dan Laporan.
  2. Menulis dan menjalankan suite pengujian otomatis `tests/test_api.py` (`pytest` + `TestClient`, min. 6 skenario valid & error `422`).
  3. Mendokumentasikan bukti pengujian API (screenshot `/docs`, output JSON, log `pytest -v`) ke `docs/api_test_evidence.md`.
  4. Melakukan audit kepatuhan terhadap seluruh 9 komponen rubrik `CBL_AI_2026_TRPL.docx` sebelum pengumpulan final.

#### Role 4B — Tatag Wildan Baihaqy (`250215031`) · *Data Visualization, Presentation Designer & Code Reviewer*
- **File yang dimiliki:** `docs/outline_presentasi.md`, dek slide presentasi final, `docs/qa_study_guide.md`.
- **Tugas Konkret:**
  1. Bertindak sebagai **Reviewer independen** untuk PR/kode di GitHub: menguji *Restart & Run All* pada kedua notebook, menguji `uvicorn` & `pytest` di lingkungan bersih, dan memastikan angka di notebook, API, laporan, dan slide 100% sinkron.
  2. Memoles kualitas visual grafik EDA, Elbow/Silhouette, dan PCA 2D agar estetis, mudah dibaca, dan siap masuk ke slide presentasi.
  3. Merancang dek **Slide Presentasi (10–12 slide)** yang sistematis dan visual (Rubrik #8, 10%).
  4. Menyusun **Panduan Tanya Jawab Individu (`docs/qa_study_guide.md`)** dan memimpin gladi resik presentasi + simulasi Q&A silang seluruh 5 anggota.

### 6.3 Matriks RACI (5 Anggota Kelompok 4)

*Keterangan: **R** = Responsible (pelaksana), **A** = Accountable (penanggung jawab akhir), **C** = Consulted (dimintai masukan), **I** = Informed (diberi info).*

| Deliverable / Tahapan | Afdila (Data/Docs) | Rifki (PM/ML) | Hazel (FastAPI) | Dea (BA/QA) | Tatag (Viz/Review) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Dataset mentah & `data_dictionary.md` | **R / A** | C | I | C | I |
| `01_eda_preprocessing.ipynb` & `customers_rfm_clean.csv` | **R / A** | C | I | C | C (Viz/Review) |
| `02_modeling_evaluation.ipynb`, `.joblib`, `model_metadata.json` | C | **R / A** | C | C (Segmen Bisnis) | C (Review) |
| `api/*` (FastAPI) & `examples/*.json` | I | C | **R / A** | C (QA) | C (Review) |
| `tests/test_api.py` & `docs/api_test_evidence.md` | I | I | C | **R / A** | C |
| Laporan Akhir (`docs/laporan_akhir.md`/`.docx`) | **R / A** | C | C | C | C |
| Slide Presentasi & `docs/qa_study_guide.md` | C | C | C | C | **R / A** |
| **Gladi Resik & Penguasaan Q&A Individu** | **R** | **R / A** | **R** | **R** | **R** |

### 6.4 Protokol Wajib Penguasaan Individu (Persiapan Q&A Dosen)
Karena nilai individu adalah pengali langsung terhadap nilai kelompok, **setiap anggota wajib mampu menjawab 5 pertanyaan inti berikut** tanpa melihat catatan:
1. Mengapa proyek ini memilih **Unsupervised Learning (RFM Clustering)** bukan Supervised Learning?
2. Masalah apa saja yang ditemukan pada dataset mentah *XYZ Print* dan bagaimana cara membersihkannya (termasuk kenapa item Rp 0 & anomali Rp 0,1 difilter, serta kenapa outlier B2B tidak dibuang)?
3. Mengapa fitur RFM harus ditransformasi dengan **`log1p` dan `StandardScaler`** sebelum K-Means?
4. Bagaimana cara menentukan jumlah klaster `k` terbaik dan apa arti **Silhouette Score** yang diperoleh?
5. Bagaimana alur kerja file `.joblib` hingga menghasilkan respons JSON ketika pengguna menekan tombol **Execute** di `/docs` FastAPI?

---

## 7. Rujukan Panduan Pengerjaan Teknis (*Execution Playbook*)

Untuk menjaga agar tidak ada duplikasi instruksi, **seluruh panduan pengerjaan teknis langkah-demi-langkah (step-by-step)** telah disatukan ke dalam dokumen pendamping resmi di root proyek:

> **Dokumen Panduan Pengerjaan Tunggal:** **`Implementation_Plan_UAS_KCB.docx`** (Versi 2.0 — Terpadu untuk Dataset UMKM *XYZ Print*)

Ringkasan pemetaan bagian di dalam `Implementation_Plan_UAS_KCB.docx` untuk setiap peran:

| Fase di `Implementation_Plan_UAS_KCB.docx` | Peran & Anggota Terkait | Isi Panduan & Referensi Siap Pakai |
| :--- | :--- | :--- |
| **Bab 2 — Fase 0: Onboarding Git & `.venv`** | Semua 5 Anggota (Koord: **Rifki**) | Perintah push baseline Tahap 2, `git clone`, instal `requirements.txt`, pembuatan 5 branch `feat/*`, & aturan anti-konflik merge |
| **Bab 3 — Tahap 3A: EDA & Cleaning** | **Role 1 — Afdila** | Referensi kode load CSV *XYZ Print*, audit 7 anomali, ekstraksi 8 kategori produk, agregasi RFM (IDR), & *Handoff Gate 1* |
| **Bab 4 — Tahap 3B: Modeling & Export** | **Role 2 — Rifki** *(+ Dea utk segmen)* | Referensi kode `Pipeline(log1p + StandardScaler)`, Skenario A vs B (`OneHotEncoder`), komparasi K-Means/Agglo/DBSCAN, tuning `k=2..8`, PCA 2D, export `.joblib` & `model_metadata.json`, & *Handoff Gate 2* |
| **Bab 5 — Tahap 4: REST API FastAPI** | **Role 3 — Hazel** | Referensi kode `api/schemas.py`, `api/predictor.py`, `api/main.py`, perintah `uvicorn`, & skenario uji Swagger UI `/docs` |
| **Bab 6 — Tahap 5: Testing, Laporan & Q&A** | **Role 4A (Dea), Role 4B (Tatag), Role 1 (Afdila)** & Semua | Referensi `tests/test_api.py` (`pytest`), eksekusi ulang notebook (`nbconvert`), kerangka Laporan Akhir 6 Bab, susunan Slide & Live Demo, serta 6 pertanyaan kritis Q&A dosen + jawabannya |

---

## 8. Jadwal & Milestone Pengerjaan (Minggu 9 – Minggu 15)

Diselaraskan dengan jadwal resmi di `CBL_AI_2026_TRPL.docx` halaman 6:

| Minggu | Fase / Tahapan | Target Milestone | PIC | Status |
| :---: | :--- | :--- | :--- | :---: |
| **Minggu 9** | Tahap 1 (Setup Proyek) | Struktur folder proyek, `.gitignore`, `.venv` lokal, `requirements.txt`, & inisiasi repo GitHub `UAS-KCB-Kel4` | **Rifki** (PM) | **Selesai** |
| **Minggu 10** | Tahap 2 (Dataset & Perencanaan) | Dataset final (*XYZ Print*, Zenodo) di `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv`, `data_dictionary.md`, `README.md`, PRD, & `Implementation_Plan_UAS_KCB.docx` | **Rifki** & **Afdila** (+ Semua) | **Selesai** |
| **Minggu 11** | Tahap 3A (EDA & Cleaning) | `01_eda_preprocessing.ipynb` & `data/processed/customers_rfm_clean.csv` lolos Handoff Gate 1 (PR #1 merged) | **Afdila** (+ **Tatag** review) | **Selesai** |
| **Minggu 12** | Tahap 3B (Modeling & Tuning) | `02_modeling_evaluation.ipynb`, komparasi 3 skenario & 3 algoritma, tuning `k=2..8`, PCA 2D, export `.joblib` & `model_metadata.json` lolos Handoff Gate 2 | **Rifki** (+ **Dea** segmen bisnis, **Tatag** review) | **Selesai** *(siap PR #2)* |
| **Minggu 13** | Tahap 4 (FastAPI Serving) | `api/*` lengkap, Swagger UI `/docs` jalan mulus, `examples/*.json` selesai lolos Handoff Gate 3 | **Hazel** (+ **Dea** uji awal) | **Berikutnya** |
| **Minggu 14** | Tahap 5 (Testing, Docs & Gladi Resik) | `pytest` 100% PASS, `docs/api_test_evidence.md`, Laporan Akhir, Slide Presentasi, `qa_study_guide.md`, & simulasi Q&A tim | **Dea**, **Tatag**, **Afdila** & Semua | Belum |
| **Minggu 14–15** | Presentasi & Pengumpulan Final | Presentasi tim, live demo `/docs`, sesi Q&A individu dengan dosen, & pengumpulan folder bukti dukung sebelum UAS | **Semua 5 Anggota** | Belum |

---

## 9. Manajemen Risiko & Mitigasi

| No | Risiko | Dampak | Mitigasi |
| :-: | :--- | :---: | :--- |
| 1 | **Konflik merge file `.ipynb` di Git** | Tinggi | Pisahkan notebook menjadi `01_eda_preprocessing.ipynb` (Role 1) dan `02_modeling_evaluation.ipynb` (Role 2) pada branch terpisah. |
| 2 | **Versi `scikit-learn` / `joblib` berbeda antar laptop anggota** | Tinggi | Seluruh anggota **wajib** menginstal dari `requirements.txt` yang sama di dalam `.venv` lokal (jangan pakai Python global). |
| 3 | **Anggota hanya mengerti bagiannya sendiri saat Q&A dosen** | Kritis | Wajibkan *code walkthrough* internal & gunakan `docs/qa_study_guide.md` sebelum presentasi (mengingat rumus `Nilai Kelompok × % Individu`). |
| 4 | **Dosen menanyakan ketidaksesuaian tahun pada nama file CSV** | Sedang | Jelaskan secara transparan merujuk pada Zenodo DOI `10.5281/zenodo.20790646` dan hasil audit tanggal aktual (`2024-05-02` s.d. `2025-10-31`) di `data_dictionary.md`. |
| 5 | **Role 3 terlambat karena menunggu model Role 2 selesai** | Sedang | Gunakan kontrak JSON `model_metadata.json` (Bab 5.3) agar Role 3 bisa membangun `api/schemas.py`, `api/main.py`, dan mock test lebih awal. |

---

## 10. Checklist Final Sebelum Pengumpulan (Final Acceptance Criteria)

- [ ] Seluruh folder tersusun rapi (`api/`, `data/raw/`, `data/processed/`, `docs/`, `examples/`, `models/`, `notebooks/`, `tests/`).
- [ ] Dataset mentah asli dan dataset olahan (`customers_rfm_clean.csv`) tersedia beserta `data/data_dictionary.md`.
- [ ] Kedua notebook (`01_eda_preprocessing.ipynb` & `02_modeling_evaluation.ipynb`) lolos *Restart & Run All* tanpa error dan dilengkapi analisis Markdown di tiap langkah.
- [ ] File `models/segmentation_pipeline.joblib` dan `models/model_metadata.json` dapat dimuat ulang oleh FastAPI tanpa error.
- [ ] Layanan FastAPI berjalan lancar melalui `.\.venv\Scripts\uvicorn.exe api.main:app --reload` dan seluruh endpoint dapat diuji langsung di `http://127.0.0.1:8000/docs`.
- [ ] `.\.venv\Scripts\pytest.exe -v` lulus 100% (semua test case hijau).
- [ ] Bukti pengujian API, contoh request/response JSON, laporan akhir, slide presentasi, dan panduan Q&A lengkap di folder `docs/` dan `examples/`.
- [ ] Seluruh anggota kelompok sudah mengikuti gladi resik dan menguasai 5 pertanyaan inti Q&A individu.
