# 01 — Setup Lingkungan, Git/GitHub Dasar, & Sterilisasi LKS AI

Panduan ini adalah materi **Sesi 1 (Onboarding)** pada **Program Intensif 15 Sesi** persiapan **LKS SMK Bidang Artificial Intelligence (KKA) Kabupaten Semarang 2027** — **PT Arsindo Solusi Teknologi (Arsintek)**.

Versi slide visual 11 halaman tersedia di [`docs/modul_git_github_v2.pdf`](../docs/modul_git_github_v2.pdf).

---

## 1. Mitos vs. Realita Hari Pertama
- Anda **tidak perlu** menguasai SSH Key, Personal Access Token (PAT), atau *branching* rumit di Sesi 1.
- Untuk mengambil repositori lab publik `https://github.com/arsintek/lks-ai-lab.git`, Anda **tidak perlu login terminal**—cukup gunakan URL **HTTPS** dan **4 perintah dasar Git**.

---

## 2. Langkah 0 — Setup Identitas Git (Cukup 1x di Awal)

```bash
git config --global user.name "Nama Lengkap Anda"
git config --global user.email "email.anda@sekolah.sch.id"
git config --global init.defaultBranch main
git config --list
```

---

## 3. Langkah 1 — Mengambil Starter Lab Tanpa Login (HTTPS)

```bash
mkdir lks-ai
cd lks-ai
git clone https://github.com/arsintek/lks-ai-lab.git
cd lks-ai-lab
```

Setelah `clone`, lakukan 4 langkah jembatan lab:
1. **MASUK**: `cd lks-ai-lab`
2. **INTIP**: `dir` (Windows) atau `ls -la` (Linux/macOS)
3. **BACA**: buka `README.md`
4. **EKSEKUSI**: siapkan `.venv`, instal 8 library resmi, lalu buka VS Code / Jupyter Notebook.

---

## 4. Langkah 2 — Setup Virtual Environment (Tepat 8 Library Resmi + Jupyter)

```bash
# 1. Buat virtual environment
python -m venv .venv

# 2. Aktifkan virtual environment
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Windows CMD:
.venv\Scripts\activate.bat
# Linux / macOS:
source .venv/bin/activate

# 3. Instal tepat 8 library resmi + Jupyter
pip install -r requirements.txt

# 4. Audit kesiapan perangkat & 8 library resmi
python scripts/verify_env_lks.py

# 5. Jalankan Jupyter Notebook (atau buka folder di VS Code)
jupyter notebook
```

Daftar **tepat 8 library resmi** sesuai Kisi-Kisi KKA LKS Kabupaten Semarang 2027:
1. `numpy` · 2. `pandas` · 3. `matplotlib` · 4. `seaborn` · 5. `scipy` · 6. `scikit-learn` · 7. `tensorflow` · 8. `opencv-python` *(+ `jupyter`)*.

---

## 5. Langkah 3 — Update Materi di Pertemuan Berikutnya (`git pull`)

Jika mentor menambahkan modul atau dataset baru, **JANGAN clone ulang**—cukup jalankan:
```bash
cd lks-ai-lab
git pull origin main
```

> **PENTING (Anti Merge Conflict):** Jangan mengubah file asli di dalam folder modul jika Anda ingin bereksperimen. Salin notebook ke folder `workspace_siswa/` (sudah otomatis diabaikan oleh `.gitignore`).

---

## 6. Aturan Emas Kebersihan & Sterilisasi LKS AI
1. **Jangan unggah file berat/kredensial**: `.venv/`, checkpoint Jupyter, file model besar (`.h5`/`.pt`), atau file `.env` wajib diabaikan oleh `.gitignore`.
2. **Sterilisasi Laptop H-1**: Hapus seluruh dokumen pribadi, nonaktifkan seluruh ekstensi AI Generatif (Copilot/Codeium/Tabnine), dan pastikan tidak ada IDE/library tambahan di luar ketentuan dewan juri (lihat [`docs/checklist_sterilisasi_h1.md`](../docs/checklist_sterilisasi_h1.md)).
3. **Siapkan Akun Pendukung Pertemuan 1**: Kumpulkan alamat **Gmail aktif** dan **username GitHub** ke mentor untuk pendaftaran akses permanen rekaman video YouTube Private.
4. Lanjutkan ke materi **Sesi 2 (Onboarding Python, NumPy, & Pandas)**: [`02_python_numpy_dasar.ipynb`](02_python_numpy_dasar.ipynb) dan [`03_pandas_eksplorasi_awal.ipynb`](03_pandas_eksplorasi_awal.ipynb).
