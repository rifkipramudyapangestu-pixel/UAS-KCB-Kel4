# Data Dictionary — Transaksi UMKM Percetakan Digital (XYZ Print)

Dokumen ini merupakan bagian dari paket bukti dukung **Dataset** sesuai ketentuan [CBL_AI_2026_TRPL.docx](../CBL_AI_2026_TRPL.docx) halaman 4 (informasi sumber data, deskripsi atribut, hasil audit kualitas data, dan dokumentasi pengolahan fitur hasil Tahap 3A).

---

## 1. Identitas & Sumber Data Resmi

| Atribut | Keterangan |
| :--- | :--- |
| **Judul Resmi Dataset** | *Transaction History Dataset of a Digital Printing MSME (XYZ Print): May 2024 – October 2025* |
| **Penulis / Kreator** | Erna Erviana |
| **Repositori Publik** | Zenodo |
| **DOI Resmi** | `10.5281/zenodo.20790646` — https://doi.org/10.5281/zenodo.20790646 |
| **Tanggal Publikasi** | 22 Juni 2026 |
| **Lokasi File Mentah (Repo)** | `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv` |
| **Ukuran File Mentah** | 619.140 bytes (~604,63 KB), format CSV (UTF-8, pemisah koma) |
| **Domain Bisnis** | UMKM Percetakan & Digital Printing Indonesia (anonim: *XYZ Print*) |
| **Mata Uang** | Rupiah Indonesia (IDR / Rp) |
| **Periode Data Aktual** | **2 Mei 2024 10:28:00 – 31 Oktober 2025 20:05:00** (547 hari / 18 bulan) |

> **Catatan Transparansi Nama File:**  
> Berkas unduhan awal sempat memiliki nama `History Transaksi UMKM XYZ Print Mei 2025 - Oktober 2026.csv`, namun hasil verifikasi langsung pada kolom `Transaction At` dan publikasi resmi Zenodo DOI `10.5281/zenodo.20790646` memastikan periode aktual adalah **2 Mei 2024 – 31 Oktober 2025** (2.715 baris di 2024 dan 6.093 baris di 2025). Demi konsistensi lintas sistem operasi (tanpa spasi/karakter khusus *en-dash*), nama file di repositori distandarkan menjadi `data/raw/transaksi_umkm_xyz_print_2024_05_2025_10.csv` **tanpa mengubah satu byte pun isi datanya** (*raw data immutability*, tetap 619.140 bytes). *(Catatan: terdapat 27 baris dengan bulan kode faktur berbeda dari tanggal transaksi, misalnya `SI25080419` bertanggal `2025-09-03`, sehingga seluruh analisis tren dan Recency konsisten mengacu pada `Transaction At`.)*

---

## 2. Ringkasan Statistik Dataset (Mentah vs Hasil Cleaning Tahap 3A)

| Metrik | Nilai Mentah | Nilai Bersih (Tahap 3A) |
| :--- | :---: | :---: |
| Total baris transaksi | 8.808 baris | **7.898 baris** |
| Total kolom | 8 kolom (termasuk `Unnamed: 7`) | **7 kolom** (transaksi) → **7 kolom** (tabel RFM) |
| Baris tahun 2024 / 2025 | 2.715 / 6.093 | 2.416 / 5.482 |
| Jumlah invoice unik (`Invoice Code`) | 5.547 faktur | **5.545 faktur** *(2 faktur terbuang: `SI25040251`, `SI25080461`)* |
| Jumlah pelanggan unik (`Customer Code`) | 2.194 pelanggan | **2.194 pelanggan** *(0 pelanggan hilang)* |
| Jumlah variasi produk/jasa (`Item Name`) | 273 jenis item | 273 item → dipetakan ke **8 kategori baku** |
| Konsistensi `Item Quantity × Item Price == Item Price Amount` | 100% cocok (0 selisih > Rp 1) | 100% cocok |
| Total Omzet Valid (`>= Rp 1.000`) | — | **Rp 909.042.082** |
| Pelanggan belanja 1x (`Frequency == 1`) | — | 1.372 pelanggan (**62,5%**) |
| Pelanggan *repeat order* (`Frequency >= 2`) | — | 822 pelanggan (**37,5%**) |
| Pelanggan loyal awal (`Frequency >= 3`) | — | 457 pelanggan (**20,8%**) |

---

## 3. Deskripsi Atribut Mentah (Raw Schema)

Setiap baris pada dataset mentah merepresentasikan **1 item produk/jasa** dalam sebuah faktur transaksi (satu `Invoice Code` dapat terdiri atas beberapa baris item).

| No | Nama Kolom | Tipe Data | Null | Contoh Nilai | Deskripsi & Catatan Bisnis |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 1 | `Invoice Code` | `string` | 0 | `SI24100331`, `SI25050137` | Nomor faktur transaksi unik (format `SI` + `YYMM` + nomor urut). Digunakan untuk menghitung **Frequency** (`nunique`). |
| 2 | `Customer Code` | `string` | 0 | `P0535`, `P0126`, `TR`, `T-R` | Kode pelanggan teranonimisasi. Mayoritas berpola `P####`; terdapat 6 baris non-standar (`TR`: 4 baris, `T-R`: 2 baris). |
| 3 | `Item Name` | `string` | 0 | `BANNER OUTDOOR 280`, `JASA DESAIN`, `MATA AYAM`, `STIKER LABEL A3` | Nama produk/jasa percetakan (273 item unik). Sumber ekstraksi fitur `dominant_category`. |
| 4 | `Item Quantity` | `float64` | 0 | `2.0`, `0.2`, `713.0`, `4148.0` | Kuantitas pesanan. Dapat berupa desimal untuk cetakan berbasis luas (m²) atau besar untuk satuan cm²/lembar. |
| 5 | `Item Price` | `float64` | 0 | `20000.0`, `65.0`, `0.0`, `0.1` | Harga satuan dalam IDR. Nilai `0.0` umumnya item bonus; nilai `65–87` valid untuk `CUTTING STIKER (SCOTLET)` per cm²; nilai `0.1` anomali. |
| 6 | `Item Price Amount` | `float64` | 0 | `46000.0`, `16500000.0`, `0.0` | Total subtotal baris (`Item Quantity × Item Price`, IDR). Digunakan untuk menghitung **Monetary** (`sum`). |
| 7 | `Transaction At` | `string` → `datetime` | 0 | `2024-10-27 11:29:00` | Tanggal dan waktu transaksi. Seluruh 8.808 baris valid untuk diparsing ke `datetime`. Digunakan untuk menghitung **Recency**. |
| 8 | `Unnamed: 7` | `string` | 8.782 | `NaN`, `'v'` | Kolom ekstra akibat *trailing comma* di file CSV; 99,70% kosong dan hanya 26 baris bernilai `'v'` (seluruhnya milik `P1862`). **Dihapus saat cleaning.** |

---

## 4. Hasil Audit Kualitas Data & Keputusan Penanganan (Tahap 3A)

Seluruh temuan berikut telah diimplementasikan pada [notebooks/01_eda_preprocessing.ipynb](../notebooks/01_eda_preprocessing.ipynb):

| No | Masalah Kualitas Data | Jumlah Temuan | Contoh / Detail | Keputusan Final yang Diterapkan |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Missing Values / Kolom Ekstra** | 8.782 null di `Unnamed: 7` (99,70%) | Hanya 26 baris berisi tanda `'v'` (`P1862`) | Kolom `Unnamed: 7` dihapus **sebelum** deduplikasi agar baris identik tidak tertahan oleh kolom sampah. |
| 2 | **Duplikasi Persis** | 191 baris (2,17%) | 1 baris di antaranya sekaligus bernilai Rp 0 | Dihapus dengan `drop_duplicates()`, menyisakan **8.617 baris**. |
| 3 | **Transaksi Bernilai Rp 0** | 719 baris mentah (718 unik pasca-dedup) | `MATA AYAM` (671 baris / 93,3%), `JASA DESAIN` gratis (16 baris), bonus lainnya | Disaring dengan aturan `Item Price Amount >= 1.000`. Hanya 1 faktur murni Rp 0 (`SI25080461`, milik `P0193`) yang ikut terbuang; seluruh 2.194 pelanggan tetap utuh. |
| 4 | **Anomali Input Harga** | 1 baris nyata (`Item Price = 0.1`) | Faktur `SI25040251` (`P0089`, `BROSUR GLOSSY 1 SISI A5 1 RIM`, Amount = Rp 0,10). *(25 baris `CUTTING STIKER (SCOTLET)` Rp 65–87/cm² tetap dipertahankan karena subtotal Rp 36.400–160.000)* | Tersaring oleh filter `Item Price Amount >= 1.000`, menyisakan **7.898 baris valid** dan **5.545 faktur**. |
| 5 | **Kode Pelanggan Non-Standar** | 6 baris (`T-R`: 2 baris, `TR`: 4 baris) | `T-R` (Mei 2025, *KAOS DTF*, Rp 595.000); `TR` (Jun & Sep 2025, *ID CARD UV* & *LANYARD*, Rp 1.753.000) | **Dipertahankan terpisah apa adanya** karena periode dan jenis produknya berbeda serta belum ada konfirmasi dari pemilik usaha bahwa keduanya merupakan entitas pelanggan yang sama. |
| 6 | **Skewness & Outlier Ekstrem (B2B)** | `frequency`: 301 outlier IQR (13,72%), skew **9,19**; `monetary_idr`: 251 outlier IQR (11,44%), skew **34,33** | Pelanggan `P0008`: 106 faktur, total belanja Rp 111.979.060 (`recency_days = 1`) | **Tidak dibuang** karena merepresentasikan pelanggan B2B/VIP utama UMKM. Disimpan dalam skala asli pada `customers_rfm_clean.csv` dan diredam transformasinya di dalam `Pipeline` Tahap 3B. |

---

## 5. Kamus Fitur Olahan (`data/processed/customers_rfm_clean.csv` & `customers_rfm_clustered.csv`)

Dataset olahan bergranularitas **1 baris per pelanggan unik (`customer_code`, $n = 2.194$)** dengan `snapshot_date = 2025-11-01`:

| Nama Fitur | Tipe | Satuan / Domain | Formula / Cara Pembentukan | Peran dalam Model |
| :--- | :--- | :--- | :--- | :--- |
| `customer_code` | `string` | ID unik (2.194 unik) | Grouping key dari `Customer Code` | Identitas (tidak masuk fitur klaster) |
| `recency_days` | `int64` | Hari (`1 – 547`) | `(snapshot_date - max(Transaction At)).days` | **Fitur utama RFM (R)** |
| `frequency` | `int64` | Jumlah faktur (`1 – 106`) | `nunique(Invoice Code)` per pelanggan | **Fitur utama RFM (F)** |
| `monetary_idr` | `float64` | Rupiah (`2.000 – 111.979.060`) | `sum(Item Price Amount)` per pelanggan | **Fitur utama RFM (M)** |
| `avg_order_value_idr` | `float64` | Rupiah / faktur | `round(monetary_idr / frequency, 2)` | Fitur pendukung EDA & profiling segmen |
| `total_items_lines` | `int64` | Jumlah baris item (`1 – 131`) | `count(Item Name)` per pelanggan | Fitur pendukung EDA & profiling segmen |
| `dominant_category` | `string` | 8 kategori bisnis baku | Modus (`mode().iloc[0]`) dari kategori produk yang dibeli pelanggan hasil pemetaan kata kunci `Item Name` | Uji **Encoding Kategorikal** (`OneHotEncoder`) & profiling strategi promosi per segmen |

> **Catatan Asumsi Fitur `dominant_category` (Transparansi Q&A):**
> 1. **Cakupan Pemetaan:** Dari 7.898 baris valid, 98,20% berhasil masuk ke 7 kategori utama (`Banner & Large Format` 49,76%, `Stiker & Label` 14,29%, `Cetak Dokumen & Kertas A3` 10,98%, `Jasa Desain` 10,37%, `Merchandise & Stempel` 7,22%, `Finishing & Aksesoris` 3,20%, `Foto, Kanvas & Akrilik` 2,38%), dan hanya 1,80% (142 baris) yang masuk ke `Lainnya`.
> 2. **Aturan *Tie-Breaking*:** Terdapat **477 pelanggan (21,7%)** yang memiliki jumlah baris seri antar kategori; fungsi `mode().iloc[0]` memilih kategori pertama secara urutan alfabetis secara deterministik.
> 3. **Catatan Kata Kunci Minor:** Kata kunci `'PIN'` juga menangkap item `'TRIPOD SPIN WHEEL D60'` (hanya beberapa baris, dampak dapat diabaikan terhadap agregat keseluruhan).

### Ringkasan Distribusi & Skewness RFM ($n = 2.194$ Pelanggan — Terverifikasi Tahap 3A)

| Metrik | Min | Q1 (25%) | Median (50%) | Mean | Q3 (75%) | P95 | Maks | Skew Asli | Skew `log1p` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Recency (hari)** | 1 | 73,25 | 168,50 | 190,62 | 291,75 | 447,00 | 547 | **0,51** | **-1,26** |
| **Frequency (faktur)** | 1 | 1 | 1 | 2,53 | 2 | 7 | 106 | **9,19** | **2,47** |
| **Monetary (IDR)** | 2.000 | 55.000 | 120.000 | 414.331 | 265.750 | 1.286.930 | 111.979.060 | **34,33** | **0,56** |

> **Implikasi ke Tahap 3B:** Karena `np.log1p` justru memperbesar kemiringan `recency_days` (`0,51 → -1,26`) sementara sangat memperbaiki `frequency` (`9,19 → 2,47`) dan `monetary_idr` (`34,33 → 0,56`), Tahap 3B secara eksplisit membandingkan skenario **`log1p` seluruh RFM** vs **`log1p` khusus `frequency` & `monetary_idr` saja** sebelum menetapkan pipeline final.
