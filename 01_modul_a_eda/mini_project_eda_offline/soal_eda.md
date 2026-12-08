# Sesi 5 — Mini Project EDA Offline — Modul A (Durasi: 2 Jam)

## Ketentuan Pelaksanaan
- **Durasi**: 120 menit (2 jam) ketat.
- **Mode**: **100% Offline** (matikan Wi-Fi, tanpa internet, tanpa AI Assistant).
- **File Kerja**: Kerjakan langsung di [`template_eda.ipynb`](template_eda.ipynb).
- **Dataset**: `../../datasets/raw/automobile.csv` (dataset utama) dan opsional validasi pada `../../datasets/raw/latihan_tabular_kotor.csv`.

---

## Skenario Studi Kasus
Sebuah perusahaan distributor otomotif ingin memahami faktor teknis apa saja yang paling memengaruhi **harga jual mobil (`price`)** dan **tingkat risiko asuransi (`symboling`)** sebelum tim *Data Science* membangun model *Machine Learning* pada tahap berikutnya.

Sebagai peserta LKS Artificial Intelligence, Anda diminta melakukan **Exploratory Data Analysis (EDA)** secara sistematis, kuantitatif, dan mudah dipahami manajemen.

---

## Daftar Tugas Wajib

1. **Inspeksi Awal & Kualitas Data (20 poin)**
   - Muat `automobile.csv` dengan mengenali simbol `?` sebagai `NaN`.
   - Laporkan dimensi dataset (`shape`), jumlah kolom numerik & kategorikal, jumlah *missing values* per kolom, serta jumlah baris duplikat.
2. **Statistik Deskriptif (20 poin)**
   - Hitung *mean*, *median*, *modus*, *Q1*, *Q3*, *IQR*, *standar deviasi*, dan *skewness* untuk minimal 5 fitur numerik utama (`price`, `horsepower`, `engine-size`, `curb-weight`, `city-mpg`).
   - Jelaskan apakah distribusi `price` simetris atau condong (*skewed*).
3. **Deteksi Outlier, Korelasi, & Uji ANOVA (30 poin)**
   - Deteksi *outlier* pada kolom `price` dan `horsepower` menggunakan metode **IQR** dan **Z-Score** ($|Z| > 3$).
   - Hitung matriks korelasi Pearson terhadap `price` dan sebutkan **Top 3 fitur** dengan korelasi positif tertinggi serta fitur berkorelasi negatif tertinggi.
   - Lakukan **One-Way ANOVA** (`scipy.stats.f_oneway`) untuk menguji apakah rata-rata `price` berbeda signifikan antar kategori `drive-wheels` atau `body-style` ($\alpha = 0.05$).
4. **Visualisasi Data & Insight Strategis (30 poin)**
   - Buat minimal **4 grafik** yang rapi (judul, label sumbu, legenda):
     1. Histogram + KDE distribusi `price`
     2. Boxplot `price` berdasarkan `body-style` atau `drive-wheels`
     3. Scatter plot `engine-size` vs `price` (dibedakan warna berdasarkan `fuel-type`)
     4. Heatmap matriks korelasi fitur numerik
   - Tuliskan **minimal 3 temuan utama (insight)** dan **rencana aksi preprocessing** untuk Modul B.

---

## Kriteria Penilaian
- Notebook wajib lulus **Restart & Run All** tanpa error.
- Mengacu pada rubrik Modul A di [`docs/rubrik_penilaian_juri.md`](../../docs/rubrik_penilaian_juri.md).
