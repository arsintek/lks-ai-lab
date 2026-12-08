# Sesi 14 — Mock Exam Terpadu (Simulasi Utama Program 15 Sesi: Modul A–D Penuh)

- **Acuan**: Program Intensif 15 Sesi PT Arsindo Solusi Teknologi (**Sesi 14**) & Kisi-Kisi KKA LKS SMK Kabupaten Semarang 2027
- **Durasi**: Simulasi penuh Modul A–D berbatas waktu (3–5 Jam) + Sesi Presentasi (15 Menit)
- **Mode**: **100% Offline** (Wajib lulus audit [`docs/checklist_sterilisasi_h1.md`](../../docs/checklist_sterilisasi_h1.md) sebelum mulai; tanpa internet & tanpa AI Generatif)
- **File Kerja**: [`starter_terpadu.ipynb`](starter_terpadu.ipynb)
- **Dataset**:
  - Dataset Utama (Klasifikasi Data Kotor & *Imbalanced*): `../../datasets/raw/latihan_tabular_kotor.csv`
  - Dataset Tambahan (Acuan Kisi-Kisi Regresi/Multi-kelas): `../../datasets/raw/automobile.csv`

---

## Skenario Ujian Terpadu
Sebuah perusahaan ritel ingin memprediksi pelanggan berisiko tinggi berhenti berlangganan (*churn* — `status_risiko = 1`) sebagaimana contoh studi kasus *Business Understanding* pada Kisi-Kisi KKA 2027 (Hal. 2). Data mentah masih kotor (memiliki duplikasi, penulisan kota tidak konsisten, *missing values*, *outlier* ekstrem, dan distribusi kelas *imbalanced*).

Anda ditugaskan menuntaskan seluruh alur **Modul A sampai Modul D** secara mandiri dalam satu sesi terpadu!

---

## Rincian Tugas & Pembobotan (100%)

| Tahap | Bobot | Deliverable Wajib |
| :--- | :---: | :--- |
| **Modul A (EDA)** | 20% | Struktur dataset, statistik deskriptif, deteksi outlier IQR/Z-Score/Boxplot, korelasi/ANOVA, & minimal 3 visualisasi |
| **Modul B (Pre-Processing)** | 20% | Cleaning missing values/duplikasi/teks, scaling, encoding, feature engineering, *data augmentation/imbalanced handling* **hanya di train**, `Pipeline` bebas *leakage* |
| **Modul C (Modeling)** | 40% | Implementasi utama **KNN** (rasio train-test 80/20 stratified), *hyperparameter tuning* (`GridSearchCV` + `StratifiedKFold`), & perbandingan variasi skenario/model |
| **Modul D (Evaluasi & Presentasi)** | 20% | **Confusion Matrix**, Accuracy, Precision, Recall, F1-Score (khususnya kelas `status_risiko=1`), skrip `.py` *clean run*, ekspor `.csv` tervalidasi, & paparan 3 pilar Judgment |

---

## Verifikasi Akhir Sebelum Pengumpulan
1. Jalankan **Kernel -> Restart & Run All** pada `starter_terpadu.ipynb` hingga sel terakhir tanpa error.
2. Validasi file `.csv` dan skrip `.py` secara otomatis:
   ```bash
   python scripts/validate_deliverables.py --csv datasets/processed/submission_terpadu.csv
   ```
3. Evaluasi capaian pada **Sesi 15 (Evaluasi Akhir & Audit H-1)** menggunakan [`docs/rubrik_penilaian_juri.md`](../../docs/rubrik_penilaian_juri.md) dan [`docs/checklist_sterilisasi_h1.md`](../../docs/checklist_sterilisasi_h1.md).
