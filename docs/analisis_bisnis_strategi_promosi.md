# Analisis Bisnis, Profiling Segmen & Strategi Promosi UMKM Percetakan Digital (*XYZ Print*)

- **Penyusun:** Dea Ameliana Saputri (`250215011`) — *Role 4A: Business Analyst & QA Testing Lead*
- **Kontribusi untuk:** Bahan Laporan Akhir (`docs/laporan_akhir.md`, koordinator: Afdila Dwiyani) dan Slide Presentasi (Tatag Wildan Baihaqy)
- **Sumber Data Aktual:** [customers_rfm_clustered.csv](../data/processed/customers_rfm_clustered.csv) ($n = 2.194$ pelanggan unik, total omzet Rp 909.042.082, periode 2 Mei 2024 – 31 Oktober 2025) & [model_metadata.json](../models/model_metadata.json)

---

## 1. Konteks Masalah Bisnis UMKM *XYZ Print*

Berdasarkan audit data transaksi selama 18 bulan (**7.898 baris valid**, **5.545 faktur**, **2.194 pelanggan unik**, total omzet **Rp 909.042.082**), ditemukan tiga tantangan bisnis utama pada operasional pemasaran *XYZ Print*:

1. **Ketimpangan Nilai Belanja (*Monetary*) yang Ekstrem:**
   Nilai kumulatif belanja pelanggan membentang dari **Rp 2.000** (pelanggan cetak satuan) hingga **Rp 111.979.060** (pelanggan korporat/B2B dengan 106 faktur), dengan median hanya **Rp 120.000** dan rata-rata **Rp 414.331**.
2. **Tingkat Pembelian Berulang (*Repeat Order*) Masih Rendah:**
   Sebanyak **1.372 pelanggan (62,5%)** baru bertransaksi satu kali (`Frequency = 1`), sementara hanya **822 pelanggan (37,5%)** yang melakukan *repeat order* (`Frequency >= 2`).
3. **Risiko Inefisiensi Promosi Seragam (*One-Size-Fits-All*):**
   Pemberian potongan harga yang sama ke seluruh pelanggan berisiko **menggerus margin keuntungan** pada pelanggan B2B/VIP yang sebenarnya lebih mengutamakan kecepatan dan layanan prioritas, sekaligus **kurang efektif** membangkitkan pelanggan lama yang sudah berbulan-bulan pasif (*at-risk*).

---

## 2. Profil Kuantitatif 4 Segmen Pelanggan (Hasil K-Means $k = 4$)

Model terbaik (**K-Means $k = 4$** dengan *Selective `log1p`* pada `frequency` & `monetary_idr` + `StandardScaler`, Silhouette Score `0,3493`, Davies-Bouldin Index `0,9264`, PCA 2D Explained Variance `89,83%`) membagi seluruh 2.194 pelanggan *XYZ Print* menjadi 4 segmen bisnis yang kontras:

| Cluster ID | Nama Segmen Bisnis | Jumlah Pelanggan | Pangsa Pelanggan | Total Omzet (IDR) | Pangsa Omzet | Median Recency (Hari) | Median Frequency (Faktur) | Median Monetary (IDR) | Median AOV (IDR) | Produk Dominan #1 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **VIP / B2B Loyal** | **139** | **6,3%** | **Rp 485.540.630** | **53,4%** | 49 hari *(mean 68,3)* | 10 *(mean 15,89; maks 106)* | Rp 1.414.000 *(mean Rp 3,49 jt)* | Rp 137.000 | Banner & Large Format (70,5%) |
| **2** | **Pelanggan Aktif Reguler** | **561** | **25,6%** | **Rp 255.335.140** | **28,1%** | 98 hari *(mean 113,5)* | 3 *(mean 2,83; maks 8)* | Rp 300.000 *(mean Rp 455 rb)* | Rp 113.333 | Banner & Large Format (66,7%) |
| **0** | **Pelanggan Baru / Potensial** | **765** | **34,9%** | **Rp 50.546.710** | **5,6%** | 108 hari *(mean 115,7)* | 1 *(mean 1,09; maks 3)* | Rp 55.000 *(mean Rp 66 rb)* | Rp 50.000 | Banner & Large Format (51,9%), Stiker (18,0%), Dokumen A3 (17,6%) |
| **3** | **Pelanggan Pasif / At-Risk** | **729** | **33,2%** | **Rp 117.619.602** | **12,9%** | 343 hari *(mean 351,9)* | 1 *(mean 1,25; maks 6)* | Rp 95.000 *(mean Rp 161 rb)* | Rp 80.000 | Banner & Large Format (61,2%) |
| **Total** | **Seluruh Pelanggan** | **2.194** | **100,0%** | **Rp 909.042.082** | **100,0%** | **168,5 hari** | **1** | **Rp 120.000** | **—** | **Banner & Large Format** |

---

## 3. *Insight* Bisnis Utama (Prinsip Pareto & Konsentrasi Omzet)

1. **Efek Pareto Ekstrem pada Segmen VIP / B2B Loyal (Cluster 1):**
   Hanya **6,3% pelanggan (139 orang)** menghasilkan **53,4% dari seluruh omzet *XYZ Print* (Rp 485,54 juta)**. Kehilangan 5–10 pelanggan VIP saja akan berdampak langsung pada arus kas bulanan perusahaan. Oleh karena itu, **prioritas #1 bisnis adalah retensi dan *account management* khusus untuk segmen ini**, bukan sekadar diskon massal.
2. **Tulang Punggung Pendapatan dari 2 Segmen Teratas (Cluster 1 + Cluster 2):**
   Gabungan segmen **VIP / B2B Loyal (6,3%)** dan **Pelanggan Aktif Reguler (25,6%)** hanya mewakili **31,9% populasi pelanggan (700 orang)**, tetapi menyumbang **81,5% total omzet (Rp 740,88 juta)**. Mengonversi sebagian segmen Aktif Reguler naik kelas menjadi VIP merupakan peluang pertumbuhan omzet tercepat dengan biaya akuisisi terendah.
3. **Potensi Konversi Terbesar di Segmen Baru / Potensial (Cluster 0):**
   Segmen ini memiliki jumlah pelanggan terbanyak (**765 orang / 34,9%**), namun baru berkontribusi **5,6% omzet (Rp 50,55 juta)** karena mayoritas baru memesan 1 kali dengan nilai kecil (median Rp 55.000). Menariknya, proporsi produk *Stiker & Label* (18,0%) dan *Cetak Dokumen & Kertas A3* (17,6%) di segmen ini paling tinggi dibanding segmen lain—menandakan banyak pembeli ritel/UMKM pemula yang bisa di-*cross-sell* ke cetak *Banner* atau paket branding lengkap.
4. **Aset Tidur pada Segmen Pasif / At-Risk (Cluster 3):**
   Sebanyak **729 pelanggan (33,2%)** pernah berbelanja total **Rp 117,62 juta (12,9% omzet)**, termasuk beberapa pelanggan bernilai besar hingga Rp 3,84 juta, tetapi sudah rata-rata hampir 1 tahun (**median 343 hari**) tidak kembali bertransaksi. Reaktivasi sebagian kecil segmen ini jauh lebih murah dibanding mencari pelanggan baru dari nol.

---

## 4. Matriks Strategi Promosi, Retensi & Alokasi Anggaran UMKM

| Segmen | Tujuan Bisnis Utama | Strategi Promosi & Layanan Spesifik Percetakan | Kanal & Frekuensi Komunikasi | Saran Porsi Anggaran Promo | KPI Keberhasilan (Target 3–6 Bulan) |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Cluster 1 — VIP / B2B Loyal** *(6,3% pelanggan, 53,4% omzet)* | **Retensi maksimal & menjaga loyalitas** *(Zero Churn)* | • Skema **harga grosir bertingkat** (*tiered pricing*) untuk cetak *Banner & Large Format*.<br>• **Jalur prioritas antrean produksi** (*express lane*) & gratis finishing standar (mata ayam/potong).<br>• **Termin pembayaran fleksibel** (mis. tempo 7–14 hari bagi instansi/EO terverifikasi) & **PIC WhatsApp khusus**. | WhatsApp pribadi PIC (1-on-1), *follow-up* berkala tiap 30 hari & evaluasi kebutuhan cetak event. | **35%** *(fokus retensi & layanan nilai tambah, bukan perang diskon)* | Tingkat retensi VIP **>= 90%**; rata-rata Recency turun dari 49 hari ke **<= 35 hari**. |
| **Cluster 2 — Pelanggan Aktif Reguler** *(25,6% pelanggan, 28,1% omzet)* | **Upselling & mendorong naik kelas ke VIP** | • **Paket *bundling* cetak** (mis. Banner + Stiker Label + gratis jasa desain ringan/mata ayam).<br>• **Kartu poin loyalti digital** (mis. cetak 5x gratis voucher cetak Rp 50.000 pada transaksi ke-6).<br>• Penawaran *volume discount* untuk minimal belanja >= Rp 500.000/faktur. | WhatsApp Business Broadcast tersegmentasi (2x/bulan) & lampiran katalog promo di struk/faktur. | **30%** | **15%–20%** pelanggan Aktif Reguler naik ke segmen VIP; median AOV naik **>= 15%**. |
| **Cluster 0 — Pelanggan Baru / Potensial** *(34,9% pelanggan, 5,6% omzet)* | **Konversi transaksi ke-2** (*First-to-Second Order*) | • **Voucher diskon 10% untuk pemesanan kedua** dengan masa berlaku **30 hari** sejak transaksi pertama.<br>• Pengiriman **katalog layanan lengkap** (*Banner, Stiker, Dokumen A3, Merchandise*) via WhatsApp pasca-transaksi agar mereka tahu seluruh layanan *XYZ Print* (*cross-selling*). | Pesan otomatis WhatsApp H+3 dan H+21 setelah pesanan pertama selesai. | **20%** | Konversi *repeat order* meningkat dari 37,5% (keseluruhan) menjadi **>= 45%** untuk kohort baru. |
| **Cluster 3 — Pelanggan Pasif / At-Risk** *(33,2% pelanggan, 12,9% omzet)* | **Reaktivasi (*Win-Back*) berbiaya rendah** | • **Kampanye *win-back* musiman** berbatas waktu (promo spanduk Ramadhan/Lebaran, 17 Agustus, kalender akhir tahun, atau stiker kemasan UMKM).<br>• Kupon *"Kami Rindu Anda"* potongan langsung Rp 15.000 (min. belanja Rp 100.000).<br>• Prioritaskan kontak personal untuk sub-grup pasif yang dulu pernah berbelanja > Rp 500.000. | Broadcast WhatsApp musiman (1x/kuartal) & pesan personal untuk eks-pelanggan bernilai tinggi. | **15%** | Tingkat reaktivasi (*win-back rate*) **>= 10%–15%** (sekitar 75–110 pelanggan aktif kembali). |

---

## 5. Integrasi Strategi Bisnis ke Layanan REST API FastAPI

Nilai tambah utama dari proyek ini adalah bahwa **strategi bisnis di atas tidak berhenti di dokumen laporan**, melainkan tertanam langsung pada artefak [model_metadata.json](../models/model_metadata.json) dan disajikan secara *real-time* melalui endpoint **`POST /predict`** dan **`POST /predict/batch`** di FastAPI:
- Saat admin atau tim pemasaran *XYZ Print* memasukkan data RFM pelanggan baru atau daftar pelanggan bulanan (hingga 500 pelanggan sekaligus), API secara otomatis mengembalikan:
  1. `cluster_id` & `segment_name` (posisi segmen pelanggan),
  2. `description` (ringkasan perilaku belanja),
  3. `recommended_action` (aksi promosi langsung yang siap dieksekusi tim WhatsApp/CS), serta
  4. `distance_to_centroid` & `all_cluster_distances` (indikator seberapa kuat pelanggan cocok dengan segmennya atau seberapa dekat dengan segmen tetangga untuk peluang *upselling*).
