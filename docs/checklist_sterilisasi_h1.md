# Checklist Sterilisasi Laptop, Audit H-1, & Tata Tertib LKS AI (KKA 2027)

Dokumen ini diselaraskan langsung dengan **Kisi-Kisi KKA LKS SMK Kabupaten Semarang 2027 (Hal. 8–9)** serta **Proposal Pelatihan PT Arsindo Solusi Teknologi (Program 15 Sesi)**. Digunakan oleh peserta dan guru pendamping/mentor saat **Sesi 15 (Evaluasi Akhir & Audit H-1)** dan **Uji Coba H-1**.

---

## 1. Spesifikasi Perangkat & Kesiapan Laptop Mandiri
- [ ] Laptop prosesor **64-bit**, **RAM minimal 4 GB** *(sangat disarankan **≥ 8 GB** agar TensorFlow & Jupyter lancar)*.
- [ ] Ruang penyimpanan kosong **minimal 20–30 GB**.
- [ ] Sistem operasi Windows/Linux terbarui, baterai sehat & charger berfungsi normal.
- [ ] Port display (HDMI / USB-C) siap untuk presentasi Modul D.

---

## 2. Sterilisasi Penyimpanan & Larangan Aplikasi Tambahan (Audit H-1)
- [ ] **Sterilisasi Penyimpanan (Tata Tertib #9)**: Ruang penyimpanan laptop **bersih dari dokumen pribadi** — hanya boleh berisi **file sistem dan aplikasi lomba**. Hapus seluruh proyek lama, catatan kode, PDF modul, cheatsheet, dan dataset latihan pribadi, lalu kosongkan **Recycle Bin / Trash**.
- [ ] **Larangan Aplikasi Tambahan (Tata Tertib #8)**: Dilarang keras menginstal IDE, library, atau software lain di luar ketentuan dewan juri.
  - Bahasa resmi: **Python 3**
  - IDE resmi: **Visual Studio Code** dan/atau **Jupyter Notebook**
  - **Tepat 8 Library Resmi**: `numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `tensorflow`, `opencv-python` *(+ `jupyter`)*.
- [ ] **Larangan AI Generatif**: Copot (*uninstall*) seluruh ekstensi AI di VS Code/Jupyter (GitHub Copilot, Codeium, Tabnine, Continue, dll.) serta *Sign Out* dari seluruh akun browser (ChatGPT, Gemini, Claude, GitHub, Google Drive) dan bersihkan cache/riwayat browser.

---

## 3. Verifikasi Otomatis Lingkungan Python (H-1)
- [ ] Jalankan skrip audit otomatis:
  ```bash
  python scripts/verify_env_lks.py --strict-extras
  ```
- [ ] Pastikan seluruh **8 library resmi + Jupyter** berstatus **PASS** dan **0 paket SDK AI eksternal** terdeteksi.
- [ ] Uji membuka **Jupyter Notebook** dan **VS Code** dalam mode **Airplane Mode (offline)**, lalu pastikan eksekusi sel Python & skrip `.py` berjalan lancar tanpa error.

---

## 4. Ringkasan 14 Tata Tertib Resmi Lomba (Kisi-Kisi Hal. 9)
1. **Waktu Kehadiran**: Hadir di ruangan **15 menit sebelum jadwal** lomba dimulai.
2. **Sesi Tanya Jawab Soal**: Hanya terbuka sebelum lomba dimulai; tidak ada pertanyaan saat pengerjaan berjalan.
3. **Toleransi Kendala Teknis**: Peserta mendapat waktu tambahan jika mengalami kerusakan alat/software saat lomba berlangsung.
4. **Konsekuensi Keterlambatan**: Tidak ada perpanjangan waktu briefing maupun pengerjaan jika datang terlambat.
5. **Kesiapan Laptop Mandiri**: Membawa laptop sesuai spesifikasi juknis dengan seluruh software pendukung terinstal mandiri.
6. **Pengecekan & Serah Terima**: Laptop wajib diperiksa panitia dan dibuatkan **Berita Acara Serah Terima** sebelum lomba.
7. **Larangan Internet & Komunikasi**: Dilarang membawa alat komunikasi atau menyalakan internet (*offline mode*), namun dibantu **setting LAN lokal** oleh panitia untuk kolaborasi tim.
8. **Larangan Aplikasi Tambahan**: Dilarang menginstal IDE, library, atau software lain di luar ketentuan juri.
9. **Sterilisasi Penyimpanan**: Penyimpanan bersih dari dokumen pribadi dan diperiksa pada H-1.
10. **Uji Coba H-1**: Menguji coba seluruh alat & software pada H-1, lalu menandatangani **Berita Acara Kesesuaian Komputer**.
11. **Bantuan Teknis Hari-H**: Segala kendala teknis saat lomba hanya boleh ditangani oleh panitia.
12. **Izin Kebutuhan Pribadi**: Tidak ada tambahan waktu untuk ke toilet atau mengambil makanan.
13. **Sanksi Kecurangan**: Segala bentuk kecurangan dikenai sanksi pengurangan nilai oleh dewan juri.
14. **Keputusan Juri**: Bersifat mutlak dan tidak dapat diganggu gugat.

---

## Lembar Pengesahan Uji Coba & Audit H-1 (Simulasi Sekolah)

| Item Audit | Status (OK / Revisi) | Catatan Mentor / Guru Pendamping |
| :--- | :---: | :--- |
| Spesifikasi Hardware (RAM & Disk Kosong) | | |
| Sterilisasi Dokumen Pribadi & Ekstensi AI | | |
| Mode Offline / Airplane Mode | | |
| Hasil `verify_env_lks.py --strict-extras` (8/8 PASS) | | |
| Uji Eksekusi Offline VS Code & Jupyter | | |

- **Tanggal Audit**: `____ / ____ / 2027`
- **Nama Peserta**: `________________________`
- **Guru Pendamping / Mentor**: `________________________`
