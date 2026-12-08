# Rubrik Penilaian Juri — LKS SMK Artificial Intelligence (KKA) Kabupaten Semarang 2027

Mengacu langsung pada **Kisi-Kisi KKA LKS SMK Tingkat Kabupaten Semarang Tahun 2027 (MKKS SMK Kab. Semarang)** yang diadaptasi dari standar *WorldSkills Competition*. Penilaian dilakukan secara luring (*offline*) menggunakan dua komponen utama:
1. **Penilaian Measurement (Objektif: 0 atau 1)** — dilakukan oleh **2 orang juri**, memberikan angka **1** bila sesuai ukuran atau **0** bila tidak sesuai.
2. **Penilaian Judgment (Subjektif Terukur: Skala 0–4)** — dilakukan berdasarkan pengamatan proses kerja dan hasil kerja dengan rubrik justifikasi resmi.

**3 Kriteria Utama yang Diamati Juri:**
1. **Pemahaman Algoritma**
2. **Kekompakan** (kolaborasi tim 1–2 siswa bila beregu)
3. **Akurasi Algoritma**

---

## Skala Resmi Penilaian Judgment (0–4) — Sesuai Kisi-Kisi Hal. 4

| Skor | Deskripsi Justifikasi Resmi Kisi-Kisi LKS |
| :---: | :--- |
| **0** | Hasil **tidak mampu** merepresentasikan masalah, menampilkan *analytical solutions*, dan memberikan *proposed solutions*. |
| **1** | Hasil mampu **merepresentasikan masalah**, namun tidak mampu menampilkan *analytical solutions*, dan memberikan *proposed solutions*. |
| **2** | Hasil mampu **merepresentasikan masalah** dan **analytical solutions**, namun tidak mampu memberikan *proposed solutions*. |
| **3** | Hasil mampu **merepresentasikan masalah** dan **analytical solutions**, namun tidak mampu memberikan *proposed solutions* yang terbaik. |
| **4** | Mampu **merepresentasikan masalah**, menampilkan **analytical solutions**, dan memberikan **proposed solutions yang terbaik dengan inovasi serta kreativitas**. |

---

## Peta Pembobotan & Durasi Uji LKS (Dinormalkan 100%)

| Modul | Lingkup Kompetensi & Fokus Uji | Durasi Uji LKS | Bobot Acuan |
| :---: | :--- | :---: | :---: |
| **A** | Exploratory Data Analysis (EDA) | Hari 1 — 120 Menit (2 Jam) | **20%** *(25% pada tabel kisi-kisi awal)* |
| **B** | Data Pre-Processing (Representasi Masalah) | Hari 1 — 120 Menit (2 Jam) | **20%** |
| **C** | Machine Learning & Model Development (Problem Solving KNN) | Hari 1 — 120 Menit s.d. 6 Jam | **40%** |
| **D** | Evaluasi Model & Presentasi | Hari 2 — 120–240 Menit (2–4 Jam) | **20%** |
| **Total** | **Proyek Uji Luring 2 Hari** | **Offline Penuh** | **100%** |

---

## A. Modul A — Exploratory Data Analysis (Bobot 20%)

### Checklist Measurement (0 / 1)
- [ ] Dataset `.csv` berhasil dimuat dengan pengenalan nilai kosong (`?`, `NA`, kosong).
- [ ] Memahami dan menampilkan struktur dataset (`shape`, `info`, tipe data numerik & kategorikal).
- [ ] Menganalisis statistik deskriptif (*mean*, *median*, *modus*, kuartil, *std*) dan distribusi data.
- [ ] Menganalisis korelasi antar fitur numerik serta uji **ANOVA** (misal pengaruh fitur mobil terhadap harga jual).
- [ ] Mengidentifikasi *outlier* (data pencilan) menggunakan **IQR**, **Z-Score**, dan/atau **Boxplot**.
- [ ] Membuat visualisasi data yang informatif (histogram, scatter plot, heatmap, bar chart, / word cloud).

### Fokus Judgment (0–4)
- Ketepatan **representasi masalah** dari data mentah dan ketajaman *insight* analitis untuk tahap *pre-processing*.

---

## B. Modul B — Data Pre-Processing / Representasi Masalah (Bobot 20%)

### Checklist Measurement (0 / 1)
- [ ] Menangani *missing values* (imputasi mean/median/modus atau drop beralasan) sehingga pasca-transformasi terdapat **0 `NaN`**.
- [ ] Menghapus duplikasi data (`drop_duplicates()`).
- [ ] Melakukan normalisasi (`MinMaxScaler`) atau standarisasi (`StandardScaler`) fitur numerik.
- [ ] Melakukan *encoding* pada data kategorikal (`OneHotEncoder` / `LabelEncoder`).
- [ ] Melakukan *feature engineering* dan *feature selection* (berdasarkan korelasi/ANOVA).
- [ ] Melakukan *data augmentation* / penanganan *imbalanced data* (jika diperlukan, **hanya di data latih**).
- [ ] Membagi data *training* dan *testing* (`train_test_split`) **sebelum** fitting *imputer/scaler/encoder* (bebas *data leakage*).

### Fokus Judgment (0–4)
- Justifikasi pemilihan teknik cleaning, scaling, encoding, dan kebersihan arsitektur `Pipeline`.

---

## C. Modul C — Machine Learning & Model Development (Bobot 40%)

### Checklist Measurement (0 / 1)
- [ ] Mengimplementasikan algoritma klasifikasi utama **K-Nearest Neighbour (KNN)** dalam Python menggunakan Scikit-Learn.
- [ ] Menerapkan rasio pembagian dataset *train* dan *testing* persis sesuai ketentuan soal perlombaan.
- [ ] Melakukan optimasi/variasi eksperimen (nilai $K$, metrik jarak Euclidean/Manhattan, pembobotan jarak, validasi silang).
- [ ] Mampu mengimplementasikan model pendukung sesuai kisi-kisi bila diminta (Regresi Linear, K-Means Clustering, atau dasar Neural Networks TensorFlow / citra OpenCV).
- [ ] **Kepatuhan ketat**: hanya menggunakan **tepat 8 library resmi LKS** dan mode offline tanpa AI Generatif.

### Fokus Judgment (0–4)
- **Pemahaman Algoritma & Akurasi Algoritma**: kualitas eksperimen komparatif, mitigasi *overfitting/underfitting*, dan alasan pemilihan model final.

---

## D. Modul D — Evaluasi Model, Deliverables, & Presentasi (Bobot 20%)

### Checklist Measurement (0 / 1)
- [ ] Menghasilkan **Confusion Matrix** serta metrik **Accuracy**, **Precision**, **Recall**, dan **F1-Score** (dan **MSE/RMSE** untuk tugas regresi).
- [ ] Mencoba berbagai variasi model dan skenario pengujian guna mendapatkan hasil klasifikasi paling optimal.
- [ ] **Deliverable 1 (`.py`)**: File kode sumber bersih dan berurutan dalam format `.py` lulus **Clean Run** (`exit code 0`).
- [ ] **Deliverable 2 (`.csv`)**: File hasil prediksi `.csv` valid (0 `NaN`, tanpa `Unnamed: 0`, kolom & jumlah baris tepat).
- [ ] **Deliverable 3 (`.ipynb`)**: Seluruh cell pada notebook dijalankan berurutan dari atas ke bawah tanpa error (*Restart & Run All*).
- [ ] Pengumpulan tepat waktu sesuai batas durasi tiap modul/hari dengan format penamaan panitia.

### Fokus Judgment (0–4)
- **Representasi Masalah**: menjelaskan akar persoalan & temuan data secara lugas.
- **Analytical Solutions**: menjelaskan performa model, *error analysis* dari Confusion Matrix, dan keterbatasan model secara objektif.
- **Proposed Solutions (Kunci Skor 4)**: memberikan rekomendasi solusi terapan yang realistis, berdampak terukur, disertai inovasi & kreativitas saat paparan dan tanya jawab juri.
