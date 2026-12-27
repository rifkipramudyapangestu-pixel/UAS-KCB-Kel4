# Data Dictionary — Transaksi UMKM Percetakan Digital (XYZ Print)

Dokumen ini merupakan bagian dari paket bukti dukung **Dataset** sesuai ketentuan [CBL_AI_2026_TRPL.docx](../CBL_AI_2026_TRPL.docx) halaman 4 (informasi sumber data, deskripsi atribut, hasil audit kualitas data, dan rancangan pengolahan fitur).

---

## 1. Identitas & Sumber Data Resmi

| Atribut | Keterangan |
| :--- | :--- |
| **Judul Resmi Dataset** | *Transaction History Dataset of a Digital Printing MSME (XYZ Print): May 2024 – October 2025* |
| **Penulis / Kreator** | Erna Erviana |
| **Repositori Publik** | Zenodo |
| **DOI Resmi** | `10.5281/zenodo.20790646` — https://doi.org/10.5281/zenodo.20790646 |
| **Tanggal Publikasi** | 22 Juni 2026 |
| **Lokasi File Mentah (Repo)** | `data/raw/History Transaksi UMKM XYZ Print Mei 2025 - Oktober 2026.csv` |
| **Ukuran File Mentah** | 619.140 bytes (~604,63 KB), format CSV (UTF-8, pemisah koma) |
| **Domain Bisnis** | UMKM Percetakan & Digital Printing Indonesia (anonim: *XYZ Print*) |
| **Mata Uang** | Rupiah Indonesia (IDR / Rp) |
| **Periode Data Aktual** | **2 Mei 2024 10:28:00 – 31 Oktober 2025 20:05:00** (547 hari / 18 bulan) |

> **Catatan Transparansi Nama File:**  
> Nama berkas mentah yang diunduh tertulis `Mei 2025 - Oktober 2026`, namun hasil verifikasi langsung pada kolom `Transaction At` dan pola kode faktur (`SI24...` dan `SI25...`) memastikan bahwa periode aktual data adalah **2 Mei 2024 – 31 Oktober 2025** (2.715 baris pada tahun 2024 dan 6.093 baris pada tahun 2025), persis sesuai judul publikasi resmi di Zenodo. File mentah disimpan apa adanya tanpa modifikasi untuk menjaga keaslian data (*raw data immutability*), sementara seluruh laporan, kode, dan presentasi wajib menggunakan periode aktual **Mei 2024 – Oktober 2025**.

---

## 2. Ringkasan Statistik Dataset Mentah

| Metrik | Nilai Aktual |
| :--- | :---: |
| Total baris mentah | 8.808 baris |
| Total kolom mentah | 8 kolom (7 kolom utama + 1 kolom ekstra `Unnamed: 7`) |
| Baris tahun 2024 / 2025 | 2.715 baris (2024) / 6.093 baris (2025) |
| Jumlah invoice unik (`Invoice Code`) | 5.547 faktur |
| Jumlah pelanggan unik (`Customer Code`) | 2.194 pelanggan |
| Jumlah variasi produk/jasa (`Item Name`) | 273 jenis item |
| Konsistensi `Item Quantity × Item Price == Item Price Amount` | 100% cocok (0 baris selisih > Rp 1) |
| Baris bersih setelah deduplikasi & filter `Amount > 0` | 7.899 baris (2.194 pelanggan unik) |
| Persentase *repeat customer* (`Frequency > 1`) | 822 pelanggan (**37,5%**) |
| Pelanggan dengan `Frequency >= 3` | 457 pelanggan (**20,8%**) |

---

## 3. Deskripsi Atribut Mentah (Raw Schema)

Setiap baris pada dataset mentah merepresentasikan **1 item produk/jasa** dalam sebuah faktur transaksi (satu `Invoice Code` dapat terdiri atas beberapa baris item).

| No | Nama Kolom | Tipe Data | Null | Contoh Nilai | Deskripsi & Catatan Bisnis |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 1 | `Invoice Code` | `string` | 0 | `SI24100331`, `SI25050137` | Nomor faktur transaksi unik (format `SI` + `YYMM` + nomor urut). Digunakan untuk menghitung **Frequency** (`nunique`). |
| 2 | `Customer Code` | `string` | 0 | `P0535`, `P0126`, `TR`, `T-R` | Kode pelanggan teranonimisasi. Mayoritas berpola `P####`; terdapat 6 baris non-standar (`TR`: 4, `T-R`: 2). |
| 3 | `Item Name` | `string` | 0 | `BANNER OUTDOOR 280`, `JASA DESAIN`, `MATA AYAM`, `STIKER LABEL A3` | Nama produk/jasa percetakan (273 item unik). Sumber ekstraksi fitur `Product_Category`. |
| 4 | `Item Quantity` | `float64` | 0 | `2.0`, `0.2`, `713.0`, `4148.0` | Kuantitas pesanan. Dapat berupa desimal untuk cetakan berbasis luas (m²) atau besar untuk satuan cm²/lembar. |
| 5 | `Item Price` | `float64` | 0 | `20000.0`, `65.0`, `0.0`, `0.1` | Harga satuan dalam IDR. Nilai `0.0` umumnya item bonus; nilai `65–87` valid untuk `CUTTING STIKER (SCOTLET)` per cm²; nilai `0.1` anomali. |
| 6 | `Item Price Amount` | `float64` | 0 | `46000.0`, `16500000.0`, `0.0` | Total subtotal baris (`Item Quantity × Item Price`, IDR). Digunakan untuk menghitung **Monetary** (`sum`). |
| 7 | `Transaction At` | `string` → `datetime` | 0 | `2024-10-27 11:29:00` | Tanggal dan waktu transaksi. Seluruh 8.808 baris valid untuk diparsing ke `datetime`. Digunakan untuk menghitung **Recency**. |
| 8 | `Unnamed: 7` | `string` | 8.782 | `NaN`, `'v'` | Kolom ekstra akibat koma berlebih (*trailing comma*) di file CSV; 99,70% kosong dan hanya 26 baris bernilai `'v'`. **Dihapus saat cleaning.** |

---

## 4. Hasil Audit Kualitas Data (Pra-Cleaning) & Aturan Penanganan

Temuan berikut menjadi dasar implementasi tahap **Pembersihan & Preprocessing Data** (Rubrik #3, bobot 10%):

| No | Masalah Kualitas Data | Jumlah Temuan | Contoh / Detail | Kebijakan Penanganan di Notebook |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Missing Values / Kolom Ekstra** | 8.782 null di `Unnamed: 7` (99,70%) | Hanya 26 baris berisi tanda `'v'` (milik 1 pelanggan `P1862`) | Hapus kolom `Unnamed: 7` secara penuh dan dokumentasikan proporsi null sebelum penghapusan. |
| 2 | **Duplikasi Persis** | 191 baris (2,17%) | Seluruh 7 kolom utama identik persis | Hapus dengan `drop_duplicates()` agar Frequency & Monetary tidak terhitung ganda. |
| 3 | **Transaksi Bernilai Rp 0** | 719 baris (8,16%) | `MATA AYAM` (671 baris), `JASA DESAIN` gratis (16 baris), bonus lainnya | Pisahkan/filter baris `Item Price Amount == 0` saat menghitung total belanja agar tidak mendistorsi rata-rata harga item, tanpa menghapus pelanggan yang memiliki item berbayar lain pada invoice sama. |
| 4 | **Anomali Input Harga** | 1 baris nyata (`Item Price = 0.1`) | Invoice `SI25040251` (`P0089`, `BROSUR GLOSSY 1 SISI A5 1 RIM`, Amount = Rp 0,1). *(Catatan: 25 baris `CUTTING STIKER (SCOTLET)` Rp 65–87/cm² adalah harga valid)* | Filter anomali dengan aturan `Item Price Amount >= 1000` (atau `> 1`) sehingga harga valid `SCOTLET` (Amount Rp 36.400–160.000) tetap terjaga dan anomali Rp 0,1 terbuang. |
| 5 | **Kode Pelanggan Non-Standar** | 6 baris (2 pelanggan: `TR`, `T-R`) | Transaksi `KAOS DTF`, `ID CARD UV`, `LANYARD` bernilai Rp 44.000–930.000 | Trim spasi (`str.strip()`). Evaluasi apakah `TR` dan `T-R` merupakan entitas sama (tandai keputusan normalisasi secara transparan di notebook). |
| 6 | **Skewness & Outlier Ekstrem (B2B)** | Pelanggan top 1% (> Rp 4,65 jt) | Monetary median Rp 120.000 vs maks Rp 111.979.100; Frequency median 1 vs maks 106 | **Jangan dibuang sembarangan** (karena merupakan pelanggan VIP/B2B bernilai tinggi!). Tangani ketimpangan skala dengan `np.log1p` + `StandardScaler`, serta tampilkan analisis boxplot/IQR untuk transparansi. |

---

## 5. Kamus Fitur Turunan (Dataset Olahan — `data/processed/customers_rfm_clean.csv`)

Dataset olahan bergranularitas **1 baris per pelanggan unik (`Customer Code`)** yang akan dihasilkan pada Tahap 3:

| Nama Fitur | Tipe | Satuan / Domain | Formula / Cara Pembentukan | Peran dalam Model |
| :--- | :--- | :--- | :--- | :--- |
| `customer_code` | `string` | ID unik | Grouping key dari `Customer Code` | Identitas (tidak masuk fitur klaster) |
| `recency_days` | `int` | Hari (`>= 1`) | `(snapshot_date - max(Transaction At)).days`, dengan `snapshot_date = max(Transaction At) + 1 hari` (`2025-11-01`) | **Fitur utama RFM (R)** |
| `frequency` | `int` | Jumlah faktur (`>= 1`) | `nunique(Invoice Code)` per pelanggan | **Fitur utama RFM (F)** |
| `monetary_idr` | `float` | Rupiah (`IDR > 0`) | `sum(Item Price Amount)` per pelanggan | **Fitur utama RFM (M)** |
| `avg_order_value_idr` | `float` | Rupiah / faktur | `monetary_idr / frequency` | Fitur pendukung EDA & profiling segmen |
| `total_items_lines` | `int` | Jumlah baris item | Jumlah total item dipesan per pelanggan | Fitur pendukung EDA & profiling segmen |
| `dominant_category` | `string` (kategorikal) | 8 kategori bisnis | Kategori produk terbanyak dibeli pelanggan hasil ekstraksi kata kunci `Item Name`: `Banner & Large Format`, `Stiker & Label`, `Cetak Dokumen & Kertas A3`, `Jasa Desain`, `Finishing & Aksesoris`, `Merchandise & Stempel`, `Foto, Kanvas & Akrilik`, `Lainnya` | Demonstrasi **Encoding Kategorikal** (`OneHotEncoder`) & profiling strategi promosi per segmen |

### Ringkasan Distribusi Awal RFM (Hasil Audit Pra-Eksperimen, $n = 2.194$ Pelanggan)

| Metrik | Min | Q1 (25%) | Median (50%) | Mean | Q3 (75%) | P95 | Maks |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Recency (hari)** | 1 | 73,25 | 168,50 | 190,62 | 291,75 | 447,00 | 547 |
| **Frequency (faktur)** | 1 | 1 | 1 | 2,53 | 2 | 7 | 106 |
| **Monetary (IDR)** | 2.000 | 55.000 | 120.000 | 414.331 | 265.750 | 1.286.930 | 111.979.100 |
