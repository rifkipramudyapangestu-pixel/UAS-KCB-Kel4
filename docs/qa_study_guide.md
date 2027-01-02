pu# Panduan Tanya Jawab Individu (Q&A Study Guide) — UAS Kecerdasan Buatan (Kelompok 4)

- **Penyusun:** Tatag Wildan Baihaqy (`250215031`) — *Role 4B: Data Visualization, Presentation Designer & Code Reviewer*
- **Target Pembaca:** Seluruh 5 anggota Kelompok 4 (Rifki, Afdila, Hazel, Dea, Tatag)
- **Acuan Resmi:** [CBL_AI_2026_TRPL.docx](../CBL_AI_2026_TRPL.docx), [PRD Bab 6.4](PRD_UAS_KCB_Customer_Segmentation.md), [01_eda_preprocessing.ipynb](../notebooks/01_eda_preprocessing.ipynb), [02_modeling_evaluation.ipynb](../notebooks/02_modeling_evaluation.ipynb), dan [model_metadata.json](../models/model_metadata.json)

> **Ingat Rumus Penilaian UAS (`CBL_AI_2026_TRPL.docx` hal. 5–6):**
> $$\text{Nilai UAS} = \text{Nilai Kelompok} \times \text{Persentase Nilai Individu}$$
> Nilai individu ditentukan lewat **sesi tanya jawab pribadi bersama dosen**. Setiap anggota **wajib** menguasai keseluruhan alur proyek dari data mentah hingga REST API, bukan hanya bagian tugasnya sendiri.

---

## 1. Lembar Angka Kunci (Wajib Hafal & 100% Sinkron)

Gunakan hanya angka terverifikasi di bawah ini saat presentasi dan tanya jawab agar seluruh 5 anggota menjawab seragam:

| Kategori | Angka Resmi Terverifikasi | Sumber Kebenaran |
| :--- | :--- | :--- |
| **Sumber & Periode Data** | Zenodo DOI `10.5281/zenodo.20790646` · **2 Mei 2024 – 31 Okt 2025** (547 hari / 18 bulan) | `data/data_dictionary.md` |
| **Penyaringan Data** | **8.808 baris mentah** → hapus `Unnamed: 7` & 191 duplikat (`8.617`) → filter `>= Rp 1.000` (buang 718 Rp 0 + 1 anomali Rp 0,10) → **7.898 baris valid** | `01_eda_preprocessing.ipynb` |
| **Agregasi Pelanggan** | **5.545 faktur valid**, **2.194 pelanggan unik**, total omzet **Rp 909.042.082** (`snapshot_date = 2025-11-01`) | `customers_rfm_clean.csv` |
| **Kondisi Retensi & Skew** | **62,5% (1.372 orang)** belanja 1x; **37,5% (822 orang)** *repeat order*; Monetary `Rp 2.000 – Rp 111.979.060` (median `Rp 120.000`; skew `34,33`), Frequency skew `9,19`, Recency skew `0,51` | `01_eda_preprocessing.ipynb` |
| **Preprocessing Final** | **Skenario A2 (*Selective `log1p`*)**: `log1p` khusus `frequency` & `monetary_idr`; `recency_days` skala asli + `StandardScaler` | `02_modeling_evaluation.ipynb` |
| **Model & Metrik Final** | **K-Means (`k = 4`, `k-means++`, `n_init = 30`, `random_state = 42`)** · Silhouette **`0,3493`** · Davies-Bouldin **`0,9264`** · Calinski-Harabasz **`1.503,59`** · PCA 2D **`89,83%`** (`PC1 60,32%`, `PC2 29,51%`) | `models/model_metadata.json` |
| **4 Segmen Aktual** | **`Cluster 1` VIP/B2B Loyal:** 139 org (6,3%) · **53,4% omzet** (Rp 485,54 jt) · Med R=49, F=10, M=Rp 1,41 jt<br>**`Cluster 2` Aktif Reguler:** 561 org (25,6%) · **28,1% omzet** (Rp 255,34 jt) · Med R=98, F=3, M=Rp 300 rb<br>**`Cluster 0` Baru/Potensial:** 765 org (34,9%) · **5,6% omzet** (Rp 50,55 jt) · Med R=108, F=1, M=Rp 55 rb<br>**`Cluster 3` Pasif/At-Risk:** 729 org (33,2%) · **12,9% omzet** (Rp 117,62 jt) · Med R=343, F=1, M=Rp 95 rb | `models/model_metadata.json` |
| **Efek Pareto Utama** | 6,3% VIP = **53,4% omzet**; gabungan 2 segmen aktif (**31,9%**) = **81,5% omzet (Rp 740,88 jt)** | `analisis_bisnis_strategi_promosi.md` |
| **REST API & QA** | 4 endpoint (`/health`, `/model-info`, `/predict`, `/predict/batch`) · **`pytest` 15/15 PASSED (100%)** · 6/6 negative test → `HTTP 422` · latensi **4,9–5,8 ms** (`< 200 ms`) | `docs/api_test_evidence.md` |

---

## 2. 6 Pertanyaan Inti Wajib Dikuasai (Seluruh 5 Anggota)

### Q1. Mengapa proyek ini memilih *Unsupervised Learning (RFM Clustering)*, bukan *Supervised Learning*?
**Jawaban Inti:**
- Dataset log transaksi kasir *XYZ Print* **tidak memiliki kolom label target (*ground truth*)** seperti `"VIP"` atau `"Pasif"`.
- *Supervised Learning* membutuhkan data berlabel untuk melatih klasifikasi/regresi, sedangkan *Unsupervised Learning* (clustering) mampu menemukan batas segmen pelanggan secara objektif berdasarkan kemiripan jarak multivariat pola belanja (Recency, Frequency, Monetary), bukan pengelompokan skor manual yang subjektif.

### Q2. Mengapa nama file unduhan awal tertulis 2025–2026, padahal laporan dan analisis menyebut Mei 2024 – Oktober 2025?
**Jawaban Inti:**
- Hasil audit langsung pada kolom `Transaction At` (2.715 baris di tahun 2024, 6.093 baris di tahun 2025), pola nomor faktur (`SI24...` hingga `SI25...`), serta publikasi resmi **Zenodo DOI `10.5281/zenodo.20790646`** membuktikan periode data aktual adalah **2 Mei 2024 – 31 Oktober 2025** (547 hari / 18 bulan).
- Nama file di `data/raw/` distandarkan menjadi `transaksi_umkm_xyz_print_2024_05_2025_10.csv` **tanpa mengubah 1 byte pun isi datanya** (*raw data immutability*) dan dicatat transparan di `data/data_dictionary.md`.

### Q3. Masalah data kotor apa saja yang ditemukan, mengapa baris Rp 0 & Rp 0,10 dibuang, tetapi pelanggan Rp 111,98 juta (outlier) TIDAK dibuang?
**Jawaban Inti:**
- **Masalah data mentah yang dibersihkan:**
  1. Kolom sampah `Unnamed: 7` (8.782 null / 99,70% akibat *trailing comma*, hanya 26 tanda `'v'`) → dihapus **sebelum** deduplikasi.
  2. **191 baris duplikat persis** → dihapus (`drop_duplicates()`).
  3. **719 baris Rp 0** → didominasi bonus gratis (`MATA AYAM` 671 baris / 93,3% dan `JASA DESAIN` 16 baris) → disaring karena bukan transaksi berbayar.
  4. **1 anomali input harga Rp 0,10** (`SI25040251`, `BROSUR GLOSSY`) → tersaring oleh aturan **`Item Price Amount >= 1.000`**. Aturan ini sengaja memfilter *subtotal* (bukan *harga satuan*) agar `CUTTING STIKER (SCOTLET)` yang sah di Rp 65–87/cm² (subtotal Rp 36.400–160.000) tetap dipertahankan.
  5. **6 baris kode pelanggan non-standar (`TR` & `T-R`)** → dipertahankan terpisah karena produk dan periode transaksinya berbeda serta belum ada konfirmasi pemilik usaha.
- **Mengapa outlier `P0008` (106 faktur, Rp 111,98 juta) TIDAK dibuang?** Karena nilai tersebut **bukan kesalahan input**, melainkan pelanggan korporat/B2B yang justru merupakan **segmen VIP paling bernilai bagi UMKM**. Membuang outlier justru menghilangkan informasi bisnis terpenting; ketimpangan skalanya diredam dengan transformasi `np.log1p` + `StandardScaler`.

### Q4. Mengapa fitur RFM memakai *Selective `log1p`* (Skenario A2) dan `StandardScaler`, serta wajib dimasukkan ke dalam satu `Pipeline`?
**Jawaban Inti:**
- **Kenapa `StandardScaler` wajib?** K-Means menggunakan **jarak Euclidean**. Rentang `monetary_idr` (hingga Rp 111,98 juta) jauh lebih besar dari `frequency` (`1–106`) dan `recency_days` (`1–547`). Tanpa scaling, jarak klaster akan sepenuhnya didominasi oleh Rupiah.
- **Kenapa *Selective `log1p`* (Skenario A2), bukan `log1p` semua 3 fitur (Skenario A1)?**
  - `monetary_idr` (skew `34,33 → 0,56`) dan `frequency` (skew `9,19 → 2,47`) sangat condong ke kanan (*right-skewed*), sehingga `log1p` meredam outlier ekstrem secara halus.
  - Sebaliknya, `recency_days` distribusinya sudah cukup simetris (skew `0,51`). Jika ikut di-`log1p`, skew-nya malah memburuk jadi **`-1,26`** dan mengaburkan batas pelanggan baru vs pasif.
  - Secara empiris di `k = 4`, **Skenario A2 mengungguli A1 di seluruh metrik** (Silhouette `0,3493` vs `0,3406`; DBI `0,9264` vs `0,9912`; CH `1.503,59` vs `1.343,22`).
- **Kenapa wajib masuk ke satu `Pipeline` (`.joblib`)?** Supaya saat data pelanggan baru masuk lewat FastAPI, data tersebut melewati transformasi `selective_log` dan parameter `mean`/`std` `StandardScaler` yang **100% identik** dengan saat training (*mencegah training-serving skew*).

### Q5. Bagaimana cara menentukan `k = 4` terbaik, dan mengapa K-Means yang dipilih untuk REST API (bukan Agglomerative atau DBSCAN)?
**Jawaban Inti:**
- **Penentuan `k = 4` (uji `k = 2..8`):**
  1. Pada kurva **Elbow**, penurunan *inertia* mulai melandai di `k = 4` (`4.081 → 2.779 → 2.151 → 1.829`).
  2. `k = 4` mencapai **optimum absolut (*global optimum*)** di **Davies-Bouldin Index terendah (`0,9264`)** dan **Calinski-Harabasz Index tertinggi (`1.503,59`)**.
  3. Meski `k = 2` punya Silhouette sedikit lebih tinggi (`0,4059`), membagi 2.194 pelanggan menjadi 2 kelompok terlalu kasar secara bisnis; `k = 4` tetap memiliki Silhouette kuat (`0,3493`) dan menghasilkan 4 segmen aksi promosi yang tegas, serta stabil di 16 uji kombinasi hyperparameter.
- **Alasan K-Means menang dibanding Agglomerative & DBSCAN:**
  - **K-Means (`k = 4`):** Metrik seimbang dan kuat, distribusi ukuran klaster proporsional (`765 / 139 / 561 / 729`), serta **menyimpan koordinat centroid sehingga mendukung `.predict()` dan `.transform()` secara langsung** untuk data pelanggan baru di FastAPI.
  - **Agglomerative (`ward`):** Kalah di seluruh 3 metrik (`Sil 0,3067`, `DBI 0,9946`, `CH 1.316,38`) dan tidak mendukung `.predict()`.
  - **Agglomerative (`average`):** Meski Silhouette terlihat tinggi (`0,4202`), gagal secara bisnis karena ***chaining effect* ekstrem**: **90,1% (1.976 pelanggan)** menumpuk di 1 klaster, sementara 1 klaster hanya berisi 1 pelanggan (`P0008`), dan CH jatuh ke `422,73`.
  - **DBSCAN (`eps = 0,65`, `min_samples = 10`):** Hanya membentuk 2 klaster besar + 1,5% *noise*, performa terendah (`Sil 0,2987`, `DBI 1,3176`), dan tidak mendukung `.predict()`.

### Q6. Bagaimana alur kerja file `.joblib` hingga menghasilkan respons JSON ketika tombol *Execute* ditekan di `/docs` FastAPI?
**Jawaban Inti:**
1. **Startup (`lifespan` di `api/main.py`):** Server FastAPI memuat `models/segmentation_pipeline.joblib` dan `models/model_metadata.json` **satu kali saja** ke dalam objek singleton `SegmentationPredictor` (membuat latensi prediksi hanya ~5 ms, jauh di bawah batas NFR `< 200 ms`).
2. **Validasi Request (`api/schemas.py`):** Saat pengguna mengirim JSON ke `POST /predict` (`recency_days`, `frequency`, `monetary_idr`), **Pydantic** memvalidasi batas nilai (`recency_days >= 0`, `frequency >= 1`, `monetary_idr > 0`). Jika tidak valid (mis. negatif/nol/field hilang), API otomatis menolak dengan **`HTTP 422 Unprocessable Entity`**.
3. **Inferensi (`api/predictor.py`):** Data valid diubah menjadi `DataFrame` 1 baris → dilewatkan ke `pipeline.predict(df_in)` (otomatis menjalankan `selective_log` → `StandardScaler` → `KMeans` untuk mendapatkan `cluster_id`) dan `pipeline.transform(df_in)` (menghitung jarak Euclidean ke 4 centroid).
4. **Enrichment & Response:** `cluster_id` dicocokkan dengan `model_metadata.json` untuk melampirkan `segment_name`, `description`, `recommended_action`, `distance_to_centroid`, dan `all_cluster_distances`, lalu dikembalikan sebagai JSON `200 OK`.

---

## 3. Pertanyaan Lanjutan (Deep-Dive per Aspek Teknis)

Dosen sering mengajukan pertanyaan pendalaman di luar 6 pertanyaan inti di atas. Berikut jawabannya:

| No | Pertanyaan Pendalaman Dosen | Jawaban Singkat & Tepat |
| :-: | :--- | :--- |
| **7** | *Mengapa fitur kategorikal `dominant_category` (encoding `OneHotEncoder`) tidak dimasukkan ke model akhir?* | Sudah diuji di **Eksperimen 1 (Skenario B)**: menambahkan 8 kolom biner `0/1` dari `OneHotEncoder` memperluas dimensi menjadi 11 fitur dan mengencerkan jarak Euclidean RFM sehingga **Silhouette anjlok dari `0,3493` ke `0,2557`** (DBI memburuk ke `1,2460`). Maka model tetap memakai 3 fitur RFM murni agar akurat dan praktis di API, sementara 8 kategori produk tetap dipakai untuk profiling bisnis. |
| **8** | *Apa arti nilai Silhouette Score `0,3493`? Apakah itu cukup baik?* | Silhouette Score berada di rentang `-1` hingga `+1` (mengukur seberapa dekat titik ke klasternya sendiri dibanding klaster terdekat lain). Pada data transaksi ritel/UMKM nyata yang kontinu dan heterogen (tanpa batas kelas buatan), nilai `~0,35` disertai `DBI < 1,0` (`0,9264`), mayoritas titik di atas 0 pada Silhouette Plot, dan keterpisahan visual PCA 2D (`89,83%` varians) sudah tergolong **struktur klaster yang valid dan aplikatif**. |
| **9** | *Apa fungsi PCA 2D di proyek ini? Apakah PCA dipakai untuk melatih K-Means?* | **Tidak!** K-Means tetap dilatih pada ruang fitur 3 dimensi RFM terstandarisasi (agar tidak ada informasi yang hilang). **PCA 2D hanya dipakai untuk visualisasi** agar data 3 dimensi bisa digambar di grafik datar 2D, dan kedua komponennya (`PC1 60,32%` + `PC2 29,51%`) berhasil mempertahankan **`89,83%`** total varians data. |
| **10** | *Mengapa `Frequency` dihitung dari `nunique(Invoice Code)`, bukan jumlah baris transaksi?* | Karena 1 faktur transaksi dapat memuat beberapa baris item sekaligus (contoh: faktur `SI25070100` milik `P1814` terdiri dari `JASA DESAIN` dan `STIKER LABEL A3`). Menghitung jumlah baris akan melebih-lebihkan frekuensi kunjungan pelanggan. |
| **11** | *Kenapa di `model_metadata.json` Cluster VIP adalah `1`, bukan `0`?* | Pada K-Means, nomor ID klaster (`0, 1, 2, 3`) bersifat arbitrer mengikuti urutan inisialisasi centroid. Di `02_modeling_evaluation.ipynb` Cell 14, kami menerapkan **pemetaan deterministik berbasis median aktual** (klaster dengan median `monetary_idr` tertinggi otomatis dipetakan ke `VIP / B2B Loyal` → kebetulan jatuh di `cluster_id = 1`), lalu menyimpannya ke `model_metadata.json` agar FastAPI selalu memetakan ID secara akurat. |
| **12** | *Apa kegunaan `distance_to_centroid` dan `all_cluster_distances` pada response API?* | Nilai tersebut adalah jarak Euclidean titik pelanggan ke pusat (*centroid*) tiap klaster pada ruang terstandarisasi. Semakin kecil `distance_to_centroid`, semakin khas pelanggan tersebut di segmennya; sementara melihat jarak ke segmen tetangga (mis. pelanggan Reguler yang sudah dekat ke centroid VIP) membantu tim marketing memprioritaskan kandidat *upselling*. |
| **13** | *Apa yang terjadi jika ada pelanggan baru dengan `recency_days = 0` (baru belanja hari ini)?* | Valid! Skema Pydantic mengizinkan `recency_days >= 0`, dan `selective_log` membiarkan `recency_days` apa adanya (serta `np.log1p` untuk F & M aman di angka positif karena `frequency >= 1` dan `monetary_idr > 0`). |
| **14** | *Bagaimana cara memastikan model dan API tidak rusak saat kode diubah?* | Dengan suite pengujian otomatis `tests/test_api.py` menggunakan `pytest` + `TestClient` (15 skenario uji: endpoint sistem, 4 profil segmen, batch predict, 6 negative test HTTP `422`, dan uji latensi `< 200 ms`) yang semuanya **15/15 PASSED (100%)**. |

---

## 4. Panduan Fokus Gladi Resik & Simulasi Q&A Silang (5 Anggota)

Sebelum maju presentasi (Minggu 14–15), lakukan **simulasi Q&A silang berdurasi 20–30 menit** dengan aturan:
1. **Ronde 1 (Wajib Semua — 10 menit):** Acak **6 Pertanyaan Inti (Bagian 2)** ke 5 anggota — **jangan** memberi pertanyaan sesuai role-nya (mis. Hazel menjawab soal Data Cleaning, Afdila menjawab soal alur `.joblib` → FastAPI, Dea menjawab soal *Selective `log1p`*, Tatag menjawab soal K-Means vs Agglomerative, Rifki menjawab soal validasi Pydantic `422`).
2. **Ronde 2 (Pendalaman Role — 10 menit):** Setiap anggota menjawab 2 pertanyaan dari Bagian 3 yang paling dekat dengan bidangnya:
   - **Afdila (Role 1):** Q2, Q3, Q10 (Data cleaning, `Unnamed: 7`, filter `>= Rp 1.000`, `nunique(Invoice Code)`).
   - **Rifki (Role 2):** Q4, Q5, Q7, Q8, Q9, Q11 (Skenario A2 vs A1/B, `k=4`, PCA 2D, pemetaan ID klaster).
   - **Hazel (Role 3):** Q6, Q12, Q13 (`lifespan`, `.joblib`, Pydantic `422`, `distance_to_centroid`, live demo `/docs`).
   - **Dea (Role 4A):** Q1, Q14 + Angka Pareto & Strategi Promosi (alokasi anggaran 35/30/20/15%, `pytest` 15/15 PASS).
   - **Tatag (Role 4B):** Seluruh alur end-to-end, sinkronisasi angka lintas artefak, interpretasi grafik PCA/Elbow/Pareto, & verifikasi lintas OS/environment.
3. **Ronde 3 (Uji Live Demo — 5 menit):** Jalankan server dari laptop ber-**Python >= 3.11** (`scikit-learn==1.10.0`) agar terminal 100% bersih tanpa `InconsistentVersionWarning`, lalu praktikkan urutan 5 langkah demo di [outline_presentasi.md](outline_presentasi.md).
