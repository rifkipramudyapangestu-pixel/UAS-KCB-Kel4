# Panduan Tanya Jawab Individu (Q&A Study Guide) — UAS Kecerdasan Buatan (Kelompok 4)

- **Penyusun:** Tatag Wildan Baihaqy (`250215031`) — *Role 4B: Data Visualization, Presentation Designer & Code Reviewer*
- **Target Pembaca:** Seluruh 5 anggota Kelompok 4 (Rifki, Afdila, Hazel, Dea, Tatag)
- **Acuan Resmi:** [CBL_AI_2026_TRPL.docx](../CBL_AI_2026_TRPL.docx), [PRD Bab 6.4](PRD_UAS_KCB_Customer_Segmentation.md), [01_eda_preprocessing.ipynb](../notebooks/01_eda_preprocessing.ipynb), [02_modeling_evaluation.ipynb](../notebooks/02_modeling_evaluation.ipynb), [model_metadata.json](../models/model_metadata.json), dan [api_test_evidence.md](api_test_evidence.md)

> **Ingat Rumus Penilaian UAS (`CBL_AI_2026_TRPL.docx` hal. 5–6):**
> $$\text{Nilai UAS} = \text{Nilai Kelompok} \times \text{Persentase Nilai Individu}$$
> Nilai individu ditentukan lewat **sesi tanya jawab pribadi bersama dosen**. Setiap anggota **wajib** menguasai keseluruhan alur proyek dari data mentah hingga REST API (`data mentah → RFM → K-Means k=4 → .joblib → FastAPI /docs`), bukan hanya bagian tugasnya sendiri.

---

## 1. Lembar Angka Kunci (Wajib Hafal & 100% Sinkron)

Gunakan hanya angka terverifikasi di bawah ini saat presentasi dan tanya jawab agar seluruh 5 anggota menjawab seragam:

| Kategori | Angka Resmi Terverifikasi | Sumber Kebenaran |
| :--- | :--- | :--- |
| **Sumber & Periode Data** | Zenodo DOI `10.5281/zenodo.20790646` · **2 Mei 2024 – 31 Okt 2025** (547 hari / 18 bulan) | `data/data_dictionary.md` |
| **Penyaringan Data** | **8.808 baris mentah** → hapus `Unnamed: 7` & 191 duplikat (`8.617`) → filter `>= Rp 1.000` (buang 718 Rp 0 + 1 anomali Rp 0,10) → **7.898 baris valid** | `01_eda_preprocessing.ipynb` |
| **Agregasi Pelanggan** | **5.545 faktur valid**, **2.194 pelanggan unik**, total omzet **Rp 909.042.082** (`snapshot_date = 2025-11-01`) | `customers_rfm_clean.csv` |
| **Kondisi Retensi & Skew** | **62,5% (1.372 orang)** belanja 1x; **37,5% (822 orang)** *repeat order*; Monetary `Rp 2.000 – Rp 111.979.060` (median `Rp 120.000`; skew `34,33`), Frequency skew `9,19`, Recency skew `0,51` | `01_eda_preprocessing.ipynb` |
| **Kategori Produk** | 273 item → **8 kategori baku** (`98,2%` terpetakan ke 7 kategori utama, `1,8%` `Lainnya`); **477 pelanggan (21,7%)** mengalami seri kategori (*tie-breaking* `mode().iloc[0]`) | `data/data_dictionary.md` |
| **Preprocessing Final** | **Skenario A2 (*Selective `log1p`*)**: `log1p` khusus `frequency` & `monetary_idr`; `recency_days` skala asli + `StandardScaler` | `02_modeling_evaluation.ipynb` |
| **Model & Metrik Final** | **K-Means (`k = 4`, `k-means++`, `n_init = 30`, `algorithm = "lloyd"`, `random_state = 42`)** · Silhouette **`0,3493`** · Davies-Bouldin **`0,9264`** · Calinski-Harabasz **`1.503,59`** · PCA 2D **`89,83%`** (`PC1 60,32%`, `PC2 29,51%`) | `models/model_metadata.json` |
| **4 Segmen Aktual** | **`Cluster 1` VIP/B2B Loyal:** 139 org (6,3%) · **53,4% omzet** (Rp 485,54 jt) · Med R=49, F=10, M=Rp 1,41 jt<br>**`Cluster 2` Aktif Reguler:** 561 org (25,6%) · **28,1% omzet** (Rp 255,34 jt) · Med R=98, F=3, M=Rp 300 rb<br>**`Cluster 0` Baru/Potensial:** 765 org (34,9%) · **5,6% omzet** (Rp 50,55 jt) · Med R=108, F=1, M=Rp 55 rb<br>**`Cluster 3` Pasif/At-Risk:** 729 org (33,2%) · **12,9% omzet** (Rp 117,62 jt) · Med R=343, F=1, M=Rp 95 rb | `models/model_metadata.json` |
| **Efek Pareto Utama** | 6,3% VIP = **53,4% omzet**; gabungan 2 segmen aktif (**31,9%**) = **81,5% omzet (Rp 740,88 jt)** | `analisis_bisnis_strategi_promosi.md` |
| **REST API & QA** | 4 endpoint (`/health`, `/model-info`, `/predict`, `/predict/batch`) · **`pytest` 15/15 PASSED (100%)** · 6/6 negative test → `HTTP 422` · latensi **~5–7 ms** (`4,90–5,76 ms` warm uji Dea; `7,20 ms` rata-rata uji Rifki; target `< 200 ms`) | `docs/api_test_evidence.md` |

---

## 2. 6 Pertanyaan Wajib Inti (Wajib Dikuasai Seluruh 5 Anggota)

### Q1. Mengapa proyek ini memilih *Unsupervised Learning (RFM Clustering)*, bukan *Supervised Learning*?
Dataset transaksi kasir *XYZ Print* **tidak memiliki kolom label segmen (*ground truth*)** seperti `"VIP"` atau `"Pasif"`, sehingga *Supervised Learning* (klasifikasi/regresi) tidak dapat diterapkan secara langsung. *Unsupervised Learning* (clustering) menemukan batas kelompok pelanggan secara objektif berdasarkan kemiripan jarak multivariat pola belanja **Recency, Frequency, dan Monetary**, bukan aturan skor manual yang subjektif.

### Q2. Mengapa nama file unduhan awal tertulis 2025–2026, padahal laporan menyebut Mei 2024 – Oktober 2025?
Audit langsung pada kolom `Transaction At` (2.715 baris di 2024, 6.093 baris di 2025), pola nomor faktur (`SI24...` hingga `SI25...`), serta publikasi resmi **Zenodo DOI `10.5281/zenodo.20790646`** membuktikan periode aktual adalah **2 Mei 2024 – 31 Oktober 2025** (547 hari / 18 bulan). Nama file di `data/raw/` distandarkan ke `transaksi_umkm_xyz_print_2024_05_2025_10.csv` **tanpa mengubah 1 byte pun isi datanya** (*immutable*) dan dicatat transparan di `data/data_dictionary.md`.

### Q3. Masalah data kotor apa saja yang ditemukan, mengapa baris Rp 0 & Rp 0,10 dibuang, tetapi outlier Rp 111,98 juta TIDAK dibuang?
Kami membersihkan kolom sampah `Unnamed: 7` (8.782 null / 99,70% akibat *trailing comma*), **191 duplikat persis**, **719 baris Rp 0** (item bonus gratis seperti `MATA AYAM` 671 baris), serta **1 anomali harga Rp 0,10** (`SI25040251`, `BROSUR`) melalui filter subtotal `Item Price Amount >= 1.000` (sambil mempertahankan `CUTTING STIKER` valid Rp 65–87/cm²), sehingga tersisa **7.898 baris valid** dan **2.194 pelanggan**. Pelanggan terbesar **`P0008` (106 faktur, Rp 111,98 juta)** **TIDAK dibuang** karena bukan salah input melainkan klien B2B/VIP utama UMKM; ketimpangan skalanya diredam secara matematis dengan `np.log1p` + `StandardScaler`.

### Q4. Mengapa memakai *Selective `log1p`* (Skenario A2) + `StandardScaler`, dan wajib masuk ke dalam satu `Pipeline`?
K-Means memakai **jarak Euclidean**, sehingga `monetary_idr` (hingga Rp 111,98 juta) akan mendominasi `frequency` (`1–106`) tanpa `StandardScaler`. Kami memilih **Skenario A2 (*Selective `log1p`*)** — men-`log1p` hanya `frequency` (skew `9,19 → 2,47`) dan `monetary_idr` (`34,33 → 0,56`) sementara membiarkan `recency_days` di skala asli karena sudah simetris (skew `0,51`; jika ikut di-`log1p` malah memburuk jadi `-1,26`). Membungkus preprocessor dan K-Means dalam 1 `Pipeline` (`.joblib`) menjamin data baru di FastAPI melewati transformasi **100% identik** dengan saat training (*mencegah training-serving skew*).

### Q5. Mengapa memilih K-Means dibanding Agglomerative & DBSCAN, serta mengapa `k = 4` terbaik?
Pada pengujian `k = 2..8`, **`k = 4`** mencapai *global optimum* pada **Davies-Bouldin Index terendah (`0,9264`)** dan **Calinski-Harabasz Index tertinggi (`1.503,59`)**, melandai di kurva Elbow, stabil di 16 kombinasi hyperparameter, serta membentuk 4 persona bisnis yang tegas. **K-Means** unggul dibanding Agglomerative (`ward` kalah di seluruh 3 metrik; `average` gagal karena *chaining effect* 90,1% di 1 klaster) dan DBSCAN (hanya 2 klaster, `Sil 0,2987`), sekaligus **satu-satunya algoritma yang menyimpan centroid sehingga mendukung `.predict()` langsung** di REST API FastAPI.

### Q6. Bagaimana alur kerja file `.joblib` hingga menghasilkan respons JSON ketika tombol *Execute* ditekan di `/docs` FastAPI?
Saat server startup, `lifespan` di `api/main.py` memuat `segmentation_pipeline.joblib` dan `model_metadata.json` **sekali saja** (singleton) ke memori. Ketika pengguna mengirim JSON RFM ke `POST /predict`, **Pydantic** memvalidasi input (`R >= 0, F >= 1, M > 0`; ilegal → `HTTP 422`), lalu `pipeline.predict()` menjalankan `selective_log → StandardScaler → KMeans` untuk mendapatkan `cluster_id` dan `pipeline.transform()` menghitung jarak ke 4 centroid. Terakhir, `cluster_id` dicocokkan ke `model_metadata.json` untuk melampirkan nama segmen, rekomendasi promo, dan jarak centroid ke respons JSON `200 OK` dalam ~5–7 ms.

---

## 3. 16 Pertanyaan Pendalaman Teknis & Bisnis (Total 22 Pertanyaan Siap Q&A)

### A. Data Engineering & EDA *(Fokus Afdila — Role 1, wajib dipahami semua)*

| No | Pertanyaan Pendalaman Dosen | Jawaban Singkat & Tepat (2–3 Kalimat) |
| :-: | :--- | :--- |
| **Q7** | *Bagaimana aturan tie-breaking `dominant_category` jika 1 pelanggan membeli 2 kategori dengan jumlah sama?* | Kami menggunakan `mode().iloc[0]` dari `pandas`, yang memilih kategori pertama secara urutan alfabetis secara deterministik. Berdasarkan audit data, **477 pelanggan (21,7%)** mengalami seri kategori, dan keterbatasan ini dicatat transparan di `data/data_dictionary.md`. |
| **Q8** | *Mengapa `Frequency` dihitung dari `nunique(Invoice Code)`, bukan jumlah baris transaksi?* | Karena 1 faktur transaksi dapat berisi beberapa baris item sekaligus (contoh: `SI25070100` milik `P1814` memuat `JASA DESAIN` dan `STIKER LABEL A3`). Jika dihitung per baris, jumlah kunjungan pelanggan akan terhitung ganda (*overcounting*). |
| **Q9** | *Mengapa filter harga memakai `Item Price Amount >= 1.000`, bukan `Item Price >= 1.000`?* | Ada **25 baris `CUTTING STIKER (SCOTLET)`** dengan harga satuan valid Rp 65–87 per cm² namun total subtotalnya sah Rp 36.400–160.000. Memfilter *subtotal* (`Item Price Amount`) berhasil membuang 718 bonus Rp 0 dan 1 salah input Rp 0,10 tanpa menghapus transaksi stiker yang valid. |
| **Q10** | *Bagaimana penanganan kode pelanggan non-standar `TR` dan `T-R` (6 baris)?* | Keduanya **dipertahankan terpisah apa adanya** karena memiliki periode dan jenis produk berbeda (`T-R`: Mei 2025, *KAOS DTF*; `TR`: Jun & Sep 2025, *ID CARD UV* & *LANYARD*). Tanpa konfirmasi pemilik usaha, menggabungkannya secara paksa berisiko memalsukan data pelanggan. |
| **Q11** | *Mengapa kolom `Unnamed: 7` harus dihapus sebelum `drop_duplicates()`?* | Kolom ekstra akibat *trailing comma* itu 99,70% kosong dan hanya berisi 26 tanda `'v'` milik `P1862`. Jika tidak dihapus lebih dulu, dua baris transaksi yang sebenarnya identik bisa dianggap berbeda hanya karena perbedaan nilai pada kolom sampah tersebut. |

### B. Pemodelan ML & Evaluasi *(Fokus Rifki — Role 2, wajib dipahami semua)*

| No | Pertanyaan Pendalaman Dosen | Jawaban Singkat & Tepat (2–3 Kalimat) |
| :-: | :--- | :--- |
| **Q12** | *Mengapa `OneHotEncoder(dominant_category)` menurunkan Silhouette Score?* | Pada **Eksperimen 1 (Skenario B)**, menambahkan 8 kolom biner `0/1` memperluas dimensi dari 3 menjadi 11 fitur. Mayoritas angka `0/1` ini mengencerkan jarak Euclidean antar fitur perilaku RFM sehingga **Silhouette turun drastis dari `0,3493` ke `0,2557`** (DBI memburuk ke `1,2460`), sehingga `dominant_category` lebih tepat dipakai untuk profiling bisnis. |
| **Q13** | *Apa arti nilai Silhouette Score `0,3493`? Apakah itu cukup baik?* | Silhouette (`-1` s.d. `+1`) mengukur kedekatan titik ke klasternya sendiri dibanding klaster terdekat lain. Pada data transaksi UMKM nyata yang kontinu (tanpa batas kelas buatan), nilai **`0,3493`** disertai **`DBI < 1,0` (`0,9264`)**, **`CH = 1.503,59`**, dan keterpisahan visual PCA 2D (`89,83%`) tergolong struktur klaster yang solid dan aplikatif. |
| **Q14** | *Apakah PCA 2D dipakai untuk melatih K-Means?* | **Tidak.** K-Means tetap dilatih pada ruang fitur 3 dimensi RFM terstandarisasi agar tidak ada kehilangan informasi. PCA 2D (`PC1 60,32%` + `PC2 29,51%` = **`89,83%` varians**) hanya digunakan untuk memproyeksikan dan memvisualisasikan sebaran klaster pada grafik datar. |
| **Q15** | *Kenapa Cluster VIP memiliki `cluster_id = 1`, bukan `0`?* | Pada K-Means, penomoran ID (`0, 1, 2, 3`) bersifat arbitrer mengikuti urutan inisialisasi centroid. Di Notebook 02, kami menerapkan **pemetaan deterministik berbasis median aktual** (klaster bermedian `monetary_idr` tertinggi otomatis diberi label `VIP / B2B Loyal`, yakni `Cluster 1`) lalu menyimpannya ke `model_metadata.json`. |
| **Q16** | *Mengapa `Pipeline` `.joblib` disebut pickle-safe?* | Karena seluruh tahap di dalamnya (`ColumnTransformer`, `FunctionTransformer(np.log1p)`, `StandardScaler`, `KMeans`) hanya memakai fungsi baku `numpy` dan `scikit-learn` tanpa fungsi `lambda` custom. Ini memastikan file `.joblib` dapat dimuat ulang di proses FastAPI maupun laptop lain tanpa error deserialisasi. |

### C. Backend FastAPI & Model Serving *(Fokus Hazel — Role 3, wajib dipahami semua)*

| No | Pertanyaan Pendalaman Dosen | Jawaban Singkat & Tepat (2–3 Kalimat) |
| :-: | :--- | :--- |
| **Q17** | *Bagaimana mekanisme `lifespan` singleton di FastAPI dan apa manfaatnya?* | `@asynccontextmanager async def lifespan(app)` di `api/main.py` memuat file `.joblib` dan `model_metadata.json` **satu kali saat server startup** ke variabel global `predictor`, lalu membersihkannya saat shutdown. Tanpa `lifespan`, model akan dimuat ulang dari disk di setiap HTTP request sehingga membuat API lambat. |
| **Q18** | *Mengapa input negatif/nol ditolak dengan HTTP `422` (Pydantic)?* | Di `api/schemas.py`, `CustomerRFMRequest` memasang aturan validasi `recency_days >= 0`, `frequency >= 1`, dan `monetary_idr > 0` (plus batas `max_length=500` untuk batch). Jika input melanggar aturan atau ada field wajib hilang, Pydantic otomatis menolak sebelum masuk model dengan status standar REST **`422 Unprocessable Entity`**. |
| **Q19** | *Apa fungsi `distance_to_centroid` dan `all_cluster_distances` pada response JSON?* | Keduanya menunjukkan jarak Euclidean pelanggan terhadap pusat tiap klaster pada ruang terstandarisasi. Semakin kecil `distance_to_centroid`, semakin khas pelanggan di segmen tersebut; jarak ke segmen tetangga membantu tim marketing mendeteksi kandidat *upselling* (mis. Reguler yang hampir masuk VIP). |
| **Q20** | *Apa yang terjadi jika pelanggan baru punya `recency_days = 0` (baru belanja hari ini)?* | Input `recency_days = 0` **valid dan aman diproses**. Skema Pydantic mengizinkan `ge=0`, dan di **Skenario A2**, `recency_days` melewati jalur `passthrough` (tidak di-`log1p`), sedangkan `frequency >= 1` dan `monetary_idr > 0` selalu aman untuk `np.log1p`. |

### D. Bisnis, QA Testing & Reproduktibilitas *(Fokus Dea — Role 4A & Tatag — Role 4B)*

| No | Pertanyaan Pendalaman Dosen | Jawaban Singkat & Tepat (2–3 Kalimat) |
| :-: | :--- | :--- |
| **Q21** | *Mengapa `pytest` menggunakan `TestClient` dan bukan `requests` ke server yang menyala?* | `TestClient` (berbasis `httpx` dari FastAPI/Starlette) memanggil aplikasi ASGI secara langsung di memori sekaligus menjalankan event `lifespan` startup/shutdown lewat `with TestClient(app)`. Hasilnya pengujian jauh lebih cepat, stabil, deterministik, dan **tidak mengharuskan server `uvicorn` dijalankan terpisah** di terminal. |
| **Q22** | *Apa dampak bisnis utama proyek ini dan bagaimana cara mengukur keberhasilannya?* | Proyek mengungkap **efek Pareto**: **6,3% VIP (`Cluster 1`) menyumbang 53,4% omzet** dan **31,9% pelanggan aktif menyumbang 81,5% omzet (Rp 740,88 juta)**. Keberhasilan dievaluasi lewat KPI 3–6 bulan: retensi VIP `>= 90%`, 15–20% Reguler naik VIP, *repeat order* pelanggan baru `>= 45%`, dan *win-back rate* At-Risk `>= 10–15%`. |

---

## 4. Panduan Gladi Resik & Simulasi Q&A Silang (45 Menit — 5 Anggota)

1. **Ronde 1 — Simulasi Q&A Silang (15 menit):** Acak **6 Pertanyaan Wajib Inti (Q1–Q6)** ke seluruh 5 anggota — **jangan** memberi pertanyaan sesuai role utamanya (contoh: Hazel menjawab Q3 Cleaning, Afdila menjawab Q6 `.joblib → FastAPI`, Dea menjawab Q4 *Selective `log1p`*, Tatag menjawab Q5 K-Means vs Agglomerative, Rifki menjawab Q18 Pydantic `422`).
2. **Ronde 2 — Pendalaman Spesialis Role (10 menit):**
   - **Afdila (Role 1):** Q7, Q8, Q9, Q10, Q11.
   - **Rifki (Role 2):** Q12, Q13, Q14, Q15, Q16.
   - **Hazel (Role 3):** Q17, Q18, Q19, Q20 + live demo `/docs`.
   - **Dea (Role 4A) & Tatag (Role 4B):** Q21, Q22 + sinkronisasi angka lintas artefak & interpretasi grafik.
3. **Ronde 3 — Uji Live Demo & Reproduktibilitas (20 menit):**
   - Jalankan server `uvicorn api.main:app --reload` di laptop ber-**Python >= 3.11** (`scikit-learn==1.10.0`) agar terminal **100% bersih tanpa `InconsistentVersionWarning`**.
   - Praktikkan alur demo lengkap: `GET /health` → `GET /model-info` → `POST /predict` (VIP `C1` vs Pasif `C3`) → `POST /predict/batch` (4 profil) → `POST /predict` negatif (`HTTP 422`) → `pytest -v` (`15 passed`).
