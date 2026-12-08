# Latihan Pengayaan Mandiri — Simulasi Format LKS Hari 1 (Modul A, B, & C)

- **Status dalam Program 15 Sesi**: **Simulasi Pengayaan Opsional** (simulasi utama terjadwal berada di **Sesi 14**: [`mock_exam_terpadu/`](../mock_exam_terpadu/panduan_soal_terpadu.md)). Paket ini disediakan agar peserta dapat berlatih mandiri menggunakan format lomba resmi 2 hari.
- **Acuan**: Kisi-Kisi KKA LKS SMK Kabupaten Semarang 2027 & PT Arsindo Solusi Teknologi
- **Alokasi Waktu Format LKS**: Modul A (120 menit) + Modul B (120 menit) + Modul C (120 menit s.d. 6 jam) — *dapat dijalankan dalam blok simulasi 3–6 jam sesuai jadwal sekolah*
- **Mode**: **100% Offline** (Matikan Wi-Fi, tanpa akses internet eksternal, **dilarang menggunakan AI Generatif**)
- **File Kerja**: [`starter_hari1.ipynb`](starter_hari1.ipynb)
- **Dataset Acuan**: `../../datasets/raw/automobile.csv` (Kaggle Automobile Dataset — `toramky/automobile-dataset`)

---

## Skenario Lomba
Sebuah platform jual-beli kendaraan bekas membutuhkan sistem klasifikasi otomatis untuk mengelompokkan kendaraan ke dalam 3 kategori harga (**Ekonomis**, **Menengah**, **Premium**) menggunakan algoritma utama **K-Nearest Neighbour (KNN)** serta analisis pendukung prediksi harga numerik dan segmentasi kendaraan.

---

## Tugas Wajib Hari 1 (Selaras Kisi-Kisi Tahap I–III)

### 1. Modul A — Exploratory Data Analysis (Bobot 20% | Target: 2 Jam)
1. Memahami struktur dataset `automobile.csv` (mengenali simbol `?` sebagai `NaN`).
2. Menganalisis statistik deskriptif (*mean*, *median*, *modus*, kuartil, *std*) dan distribusi data.
3. Menganalisis korelasi antar fitur numerik serta melakukan uji **ANOVA** terhadap `price`.
4. Mengidentifikasi *outlier* (data pencilan) menggunakan **IQR**, **Z-Score**, dan **Boxplot**.
5. Membuat minimal **4 visualisasi data** informatif disertai ringkasan *insight*.

### 2. Modul B — Data Pre-Processing / Representasi Masalah (Bobot 20% | Target: 2 Jam)
1. Menangani *missing values* (data kosong) dan menghapus duplikasi data.
2. Membentuk target klasifikasi `price_tier` (3 kategori seimbang) dari baris dengan `price` valid.
3. Menerapkan `train_test_split` dengan rasio **80% Train / 20% Test** (`random_state=42`, `stratify=y`) **sebelum** fitting transformasi apa pun (bebas *data leakage*).
4. Membangun `ColumnTransformer` + `Pipeline` mencakup imputasi, normalisasi/standarisasi (`StandardScaler` / `MinMaxScaler`), *encoding* kategorikal (`OneHotEncoder(handle_unknown="ignore")`), *feature engineering* & *feature selection*.
5. Menyimpan dataset bersih siap latih ke `../../datasets/processed/hari1_clean.csv`.

### 3. Modul C — Problem Solving / Machine Learning (Bobot 40% | Fokus Utama KNN)
1. **Fokus Utama — Klasifikasi K-Nearest Neighbour (KNN)**:
   - Mengimplementasikan model *baseline* `KNeighborsClassifier(n_neighbors=5)` dalam `Pipeline`.
   - Melakukan *hyperparameter tuning* sistematis (`GridSearchCV` + `StratifiedKFold(n_splits=5)`) terhadap nilai $K$, metrik jarak (`euclidean` vs `manhattan`), dan `weights` (`uniform` vs `distance`).
2. **Kompetensi Pendukung Kisi-Kisi**:
   - Mengimplementasikan **Regresi Linear** untuk memprediksi angka `price` (laporkan **MSE**, **RMSE**, $R^2$).
   - Mengimplementasikan **K-Means Clustering** (*Elbow Method*) untuk segmentasi spesifikasi mobil tanpa label.

---

## Format Pengumpulan Hari 1 (Kisi-Kisi Hal. 6)
1. Seluruh cell di `starter_hari1.ipynb` wajib lulus **Restart & Run All** berurutan dari atas ke bawah tanpa error.
2. Hanya menggunakan **tepat 8 library resmi LKS**.
3. Simpan hasil pemodelan untuk dievaluasi, dikonversi ke `.py`, diekspor ke `.csv`, dan dipresentasikan pada **Simulasi Pengayaan Hari 2** (`../mock_exam_hari_2/`).
