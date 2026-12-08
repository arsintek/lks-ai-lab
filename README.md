# LKS AI Lab (`lks-ai-lab`)

Repositori starter lab resmi untuk **Pelatihan Intensif 15 Sesi Persiapan LKS SMK Bidang Kecerdasan Buatan (Artificial Intelligence / KKA) Tingkat Kabupaten Semarang Tahun 2027** — **PT Arsindo Solusi Teknologi (Arsintek)**.

- **Repositori Resmi**: `https://github.com/arsintek/lks-ai-lab`
- **Program Aktif**: **Program Intensif — 15 Pertemuan** (menuntaskan seluruh 4 Modul Kisi-Kisi + Mini-Project EDA + Mock Exam Terpadu + Evaluasi & Audit H-1)
- **Acuan Kurikulum**: Kisi-Kisi KKA LKS SMK Tingkat Kabupaten Semarang Tahun 2027 (MKKS SMK Kab. Semarang) & Silabus Kompetisi AI Jawa Tengah
- **Dataset Acuan Utama**: Kaggle Automobile Dataset (`https://www.kaggle.com/datasets/toramky/automobile-dataset`) — tersedia lokal di `datasets/raw/automobile.csv`
- **Mode Lomba**: **100% Offline / Local Mirror** (tanpa akses internet eksternal & **dilarang menggunakan AI Generatif**)

---

## Peta 4 Modul Kompetensi & Bobot Acuan LKS

| Folder | Modul Kompetensi | Format Uji LKS | Bobot Acuan | Sesi Pelatihan |
| :--- | :--- | :---: | :---: | :---: |
| `00_onboarding/` | Onboarding & Fondasi | Pra-Lomba | - | **Sesi 1–2** |
| `01_modul_a_eda/` | **Modul A: Exploratory Data Analysis (EDA)** | Praktik Offline (2 Jam / Hari 1) | **20%** | **Sesi 3–5** |
| `02_modul_b_preprocessing/` | **Modul B: Data Pre-Processing** | Praktik Offline (2 Jam / Hari 1) | **20%** | **Sesi 6–8** |
| `03_modul_c_modeling/` | **Modul C: Machine Learning & Model Development** | Praktik Offline (2–6 Jam / Hari 1) | **40%** | **Sesi 9–11** |
| `04_modul_d_evaluasi_presentasi/` | **Modul D: Evaluasi Model & Presentasi** | Evaluasi & Paparan (2–4 Jam / Hari 2) | **20%** | **Sesi 12–13** |
| `05_mock_exam/` | **Simulasi Ujian Offline & Evaluasi Akhir** | Mock Exam Terpadu + Bedah Rubrik | - | **Sesi 14–15** |

---

## Silabus Resmi Program 15 Sesi (Pemetaan File Lab)

| Sesi | Modul / Tahap | Ringkasan Materi Padat & Praktik Lab (Hands-On) | File / Folder Praktik di Repositori | Tools / Library |
| :---: | :--- | :--- | :--- | :--- |
| **1** | Onboarding | Pengenalan LKS AI/KKA (aturan offline & sterilisasi), setup Python/VS Code/Jupyter, akses YouTube Private, & Git/GitHub dasar (`lks-ai-lab`). | `00_onboarding/01_setup_dan_git_dasar.md`, `docs/modul_git_github_v2.pdf`, `scripts/verify_env_lks.py` | Python, VS Code, Jupyter, Git |
| **2** | Onboarding | Fondasi Python Data Science, 6 tahap metodologi ML, operasi array NumPy, & dasar Pandas (load `automobile.csv`, inspeksi, filtering). | `00_onboarding/02_python_numpy_dasar.ipynb`, `00_onboarding/03_pandas_eksplorasi_awal.ipynb` | Python, NumPy, Pandas |
| **3** | Modul A: EDA | Statistik deskriptif, analisis distribusi data, dan deteksi *outlier* (IQR, Z-Score, Boxplot). | `01_modul_a_eda/01_statistik_deskriptif.ipynb`, `01_modul_a_eda/02_outlier_korelasi_anova.ipynb` *(Bag. Outlier)* | Pandas, SciPy, Seaborn |
| **4** | Modul A: EDA | Analisis korelasi antar fitur, uji ANOVA, serta pembuatan visualisasi data (histogram, scatter, heatmap, word cloud). | `01_modul_a_eda/02_outlier_korelasi_anova.ipynb` *(Bag. Korelasi & ANOVA)*, `01_modul_a_eda/03_visualisasi_data.ipynb` | Matplotlib, Seaborn, SciPy |
| **5** | Modul A: EDA | **Mini-Project EDA Offline**: Latihan eksplorasi dataset penuh berbatas waktu 2 jam + review interpretasi data. | `01_modul_a_eda/mini_project_eda_offline/` (`soal_eda.md`, `template_eda.ipynb`) | Jupyter, Pandas, Seaborn |
| **6** | Modul B: Pre-Processing | Pembersihan data (*missing values* & duplikasi) serta normalisasi/standarisasi fitur numerik (`MinMaxScaler` / `StandardScaler`). | `02_modul_b_preprocessing/01_data_cleaning.ipynb`, `02_modul_b_preprocessing/02_scaling_dan_encoding.ipynb` *(Bag. Scaling)* | Pandas, Scikit-Learn |
| **7** | Modul B: Pre-Processing | Encoding data kategorikal (One-Hot/Label), *feature engineering* & *selection*, serta *data augmentation* / *imbalanced data*. | `02_modul_b_preprocessing/02_scaling_dan_encoding.ipynb` *(Bag. Encoding)*, `02_modul_b_preprocessing/03_feature_eng_dan_augmentasi.ipynb` | Scikit-Learn |
| **8** | Modul B: Pre-Processing | Train-Test Split dan penyusunan `Preprocessing Pipeline` bersih tanpa *data leakage*. | `02_modul_b_preprocessing/04_preprocessing_pipeline.ipynb` | Scikit-Learn Pipeline |
| **9** | Modul C: Modeling | **Klasifikasi Utama (KNN)**: Implementasi algoritma K-Nearest Neighbour di Python sesuai rasio train-test & ekspor prediksi `.csv`. | `03_modul_c_modeling/01_knn_klasifikasi_utama.ipynb` | Scikit-Learn (KNN) |
| **10** | Modul C: Modeling | **Optimasi KNN**: Tuning nilai $K$, metrik jarak (Euclidean/Manhattan), pembobotan, variasi fitur, & perbandingan eksperimen. | `03_modul_c_modeling/02_knn_optimasi_tuning.ipynb` | Scikit-Learn |
| **11** | Modul C: Modeling | Implementasi Regresi Linear, K-Means Clustering (*Elbow Method*), serta pengenalan dasar Neural Networks (TensorFlow) & pengolahan citra (OpenCV). | `03_modul_c_modeling/03_regresi_linear.ipynb`, `04_kmeans_clustering.ipynb`, `05_dasar_tensorflow_opencv.ipynb` | Scikit-Learn, TensorFlow, OpenCV |
| **12** | Modul D: Evaluasi & Presentasi | Penyusunan Confusion Matrix, perhitungan Accuracy, Precision, Recall, F1-Score, dan MSE serta analisis kesalahan prediksi. | `04_modul_d_evaluasi_presentasi/01_metrik_evaluasi.ipynb` | Scikit-Learn Metrics |
| **13** | Modul D: Evaluasi & Presentasi | Perapian kode `.py`/notebook (*clean run*), validasi format `.csv`, dan latihan presentasi *analytical & proposed solutions*. | `04_modul_d_evaluasi_presentasi/02_template_clean_run.py`, `03_format_ekspor_prediksi.ipynb`, `template_presentasi_lks.pptx` | VS Code, Jupyter |
| **14** | Simulasi Terpadu | **Mock Exam Terpadu (Offline)**: Simulasi penuh Modul A–D berbatas waktu (tanpa internet & AI Generatif) + sesi presentasi. | `05_mock_exam/mock_exam_terpadu/` (`panduan_soal_terpadu.md`, `starter_terpadu.ipynb`) | Offline Environment |
| **15** | Evaluasi Akhir | Bedah hasil Mock Exam dengan Rubrik Juri (Measurement & Judgment), audit sterilisasi laptop & 8 library resmi H-1, serta strategi kekompakan hari-H. | `docs/rubrik_penilaian_juri.md`, `docs/checklist_sterilisasi_h1.md`, `scripts/verify_env_lks.py`, `scripts/validate_deliverables.py` | Checklist Kesiapan |

> **Catatan Latihan Pengayaan Mandiri**: Folder `05_mock_exam/mock_exam_hari_1/` dan `05_mock_exam/mock_exam_hari_2/` tetap disediakan sebagai **simulasi tambahan opsional** (format LKS 2 Hari terpisah) bagi peserta yang ingin berlatih mandiri di luar 15 sesi terjadwal.

---

## Aturan Wajib LKS Offline (Sesuai Kisi-Kisi KKA 2027)

1. **IDE & Tepat 8 Library Resmi**: Gunakan hanya **Python 3**, **Visual Studio Code** dan/atau **Jupyter Notebook**, serta tepat **8 library resmi**: `numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `tensorflow`, `opencv-python`. Dilarang keras menginstal IDE/library lain di luar ketentuan juri.
2. **Mode Offline & Larangan AI Generatif**: Akses internet eksternal ditutup selama lomba (hanya LAN lokal yang disiapkan panitia bila kolaborasi tim) dan peserta dilarang menggunakan AI Generatif.
3. **Sterilisasi Laptop H-1**: Ruang penyimpanan laptop wajib bersih dari dokumen pribadi (hanya file sistem & aplikasi lomba), diuji coba H-1, dan dilengkapi berita acara kesesuaian komputer.
4. **Standar Deliverables (Modul A–D)**:
   - File kode sumber bersih dan berurutan dalam format **`.py`**.
   - File hasil prediksi dalam format **`.csv`** (0 `NaN`, kolom & baris sesuai ketentuan).
   - Seluruh cell pada **notebook `.ipynb`** dijalankan berurutan dari atas ke bawah tanpa error (*Restart & Run All*).

---

## Panduan Cepat (Quick Start — Tanpa Login GitHub)

```bash
# 1. Ambil repositori lab resmi (cukup HTTPS publik, tanpa login terminal)
git clone https://github.com/arsintek/lks-ai-lab.git
cd lks-ai-lab

# 2. Buat & aktifkan virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# 3. Instal tepat 8 library resmi LKS + Jupyter
pip install -r requirements.txt

# 4. Audit environment H-1 (cek Python, 8 library resmi, Jupyter, Disk)
python scripts/verify_env_lks.py

# 5. Uji validator deliverables (.csv & Clean Run .py)
python scripts/validate_deliverables.py --csv datasets/submissions/sample_submission.csv --script 04_modul_d_evaluasi_presentasi/02_template_clean_run.py
```

### Update Materi Sebelum Sesi Berikutnya
Salin notebook ke `workspace_siswa/` sebelum bereksperimen agar tidak terjadi *merge conflict* saat mengambil update:
```bash
git pull origin main
```

---

## Dokumen Pendukung (`docs/`)

- **Panduan Ringkas Git & GitHub LKS AI (PDF 11 Slide)**: [`docs/modul_git_github_v2.pdf`](docs/modul_git_github_v2.pdf)
- **Cheatsheet Sintaks Offline (8 Library Resmi)**: [`docs/cheatsheet_sintaks_offline.md`](docs/cheatsheet_sintaks_offline.md)
- **Rubrik Penilaian Juri (Measurement 0/1 & Judgment 0–4)**: [`docs/rubrik_penilaian_juri.md`](docs/rubrik_penilaian_juri.md)
- **Checklist Sterilisasi H-1 & 14 Tata Tertib Lomba**: [`docs/checklist_sterilisasi_h1.md`](docs/checklist_sterilisasi_h1.md)
