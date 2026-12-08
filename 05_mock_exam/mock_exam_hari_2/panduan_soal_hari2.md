# Latihan Pengayaan Mandiri — Simulasi Format LKS Hari 2 (Modul D: Evaluasi & Presentasi)

- **Status dalam Program 15 Sesi**: **Simulasi Pengayaan Opsional** (simulasi utama terjadwal berada di **Sesi 14**: [`mock_exam_terpadu/`](../mock_exam_terpadu/panduan_soal_terpadu.md)). Paket ini melatih format Hari 2 LKS secara mandiri.
- **Acuan**: Kisi-Kisi KKA LKS SMK Kabupaten Semarang 2027 & PT Arsindo Solusi Teknologi
- **Alokasi Waktu**: 2–4 Jam (120–240 Menit — teknis evaluasi + konversi `.py`/`.csv` + simulasi presentasi di hadapan mentor sebagai juri)
- **Mode**: **100% Offline** (Tanpa akses internet eksternal & **dilarang menggunakan AI Generatif**)
- **File Kerja**: [`starter_hari2.ipynb`](starter_hari2.ipynb) dan salinan [`template_presentasi_lks.pptx`](../../04_modul_d_evaluasi_presentasi/template_presentasi_lks.pptx)

---

## Tugas Wajib Hari 2 (Selaras Kisi-Kisi Tahap IV & Deliverables)

### 1. Evaluasi Mendalam & Variasi Skenario Model KNN (35%)
- Menghasilkan **Confusion Matrix** serta metrik pendukung: **Accuracy**, **Precision**, **Recall**, dan **F1-Score** (ditambah **MSE/RMSE** untuk model Regresi Linear).
- Mencoba minimal **3 variasi model / skenario pengujian** (misal variasi $K$, metrik Euclidean vs Manhattan, dan skenario seleksi fitur) dalam tabel perbandingan performa *Train* vs *Cross-Validation* vs *Test*.
- Melakukan *Error Analysis*: menjelaskan pola salah klasifikasi (*False Positive* / *False Negative*) pada Confusion Matrix.

### 2. Standarisasi Deliverables Resmi LKS: Clean Run `.py` & Ekspor `.csv` (35%)
Sesuai Kisi-Kisi Hal. 6, peserta wajib mengumpulkan 3 luaran bersih:
1. **Notebook `.ipynb`**: lulus **Restart & Run All** dari atas ke bawah tanpa error.
2. **Skrip `.py` bersih & berurutan** (`clean_run_hari2.py`), mengacu pada [`02_template_clean_run.py`](../../04_modul_d_evaluasi_presentasi/02_template_clean_run.py).
3. **File hasil prediksi `.csv`** (`../../datasets/processed/submission_hari2.csv`) dengan kolom `id,predicted_class,predicted_price` (0 `NaN`, tanpa kolom indeks).

Validasi otomatis wajib sebelum pengumpulan:
```bash
python scripts/validate_deliverables.py --csv datasets/processed/submission_hari2.csv --script workspace_siswa/clean_run_hari2.py
```

### 3. Simulasi Presentasi Berbasis 3 Pilar Rubrik Judgment (30%)
Mengacu pada skala **Judgment 0–4 Kisi-Kisi Hal. 4**, untuk meraih **Skor 4** paparan Anda (8–10 slide, 10 menit paparan + 5 menit tanya-jawab) wajib menuntaskan 3 pilar secara utuh:
1. **Representasi Masalah**: merumuskan masalah bisnis, profil data, dan temuan EDA secara jelas.
2. **Analytical Solutions**: menjelaskan *preprocessing* bebas *leakage*, pemilihan & optimasi KNN, serta *error analysis* berbasis metrik objektif.
3. **Proposed Solutions Terbaik (dengan Inovasi & Kreativitas)**: menyajikan rekomendasi penerapan nyata, dampak bisnis terukur, dan ide pengembangan inovatif.

> **Lanjutan (Sesi 15 — Evaluasi Akhir & Audit H-1)**: Hasil simulasi dibedah menggunakan [`docs/rubrik_penilaian_juri.md`](../../docs/rubrik_penilaian_juri.md) dilanjutkan audit sterilisasi H-1 via [`docs/checklist_sterilisasi_h1.md`](../../docs/checklist_sterilisasi_h1.md).
