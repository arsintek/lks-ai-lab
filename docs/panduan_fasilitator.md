# Panduan Fasilitator — Kalibrasi Beban Kelas AI (LKS KKA 2027)

Dokumen kerja untuk **fasilitator/mentor**, bukan untuk peserta.

Latar: sesi 1–2 peserta mengeluh kelelahan sampai sakit. Penyebab bukan isi repo
(notebook onboarding hanya memakai `numpy` + `pandas`), tapi **beban kognitif yang
disampaikan di kelas melebihi isi notebook**.

---

## 1. Aturan 8 Library: sebut, jangan ajarkan

Kisi-Kisi mewajibkan **tepat 8 library resmi** terpasang. Itu syarat **lingkungan**,
bukan materi pertemuan 1.

| Sesi | Perlakuan 8 library |
| :---: | :--- |
| 1–2 | **Sebut sekali, 2 menit.** Cukup: "lomba pakai 8 library ini, sekarang kita hanya pakai dua: numpy dan pandas. Enam sisanya nanti saat modulnya." Tunjukkan cheat sheet-nya ada, tidak perlu dihafal. |
| 3–5 | `matplotlib`, `seaborn` (visualisasi EDA) |
| 5, 12 | `scipy` (ANOVA, Z-score) |
| 9–11 | `scikit-learn` (KNN, regresi, K-Means) |
| 11 | `tensorflow`, `opencv-python` (dasar NN & citra) |

**Jangan** mendemokan import 8 library di pertemuan 1. Itu 8 nama asing tanpa konteks
pakai — memori kerja peserta habis sebelum materi inti dimulai.

Instalasi & verifikasi tetap dilakukan, tapi lewat skrip:

```bash
python scripts/verify_env_lks.py --strict-extras
```

Peserta cukup melihat output **PASS 8/8**. Tidak perlu memahami isi tiap library.

---

## 2. Sesi 2 — kurangi, jangan tambah

Isi notebook yang dipakai:

- `02_python_numpy_dasar.ipynb` — ndarray, shape, mean/median/std, percentile, latihan jarak Euclidean
- `03_pandas_eksplorasi_awal.ipynb` — read_csv, head, info, isnull, loc/filter, groupby

**Keluarkan dari sesi 2:** bagian **"6 Tahap Alur Kerja Machine Learning"**.
Itu kerangka seluruh 15 sesi, bukan materi Python. Sampaikan sebagai **satu slide
di akhir** ("peta perjalanan kita"), atau pindahkan ke sesi 3 saat mulai EDA.
Menyampaikan 6 tahap + struktur data Python + NumPy + Pandas dalam 180 menit
adalah 4 topik besar sekaligus.

**Target sesi 2 (realistis):**
1. `np.array`, `.shape`, operasi aritmetika antar array
2. `np.mean`, `np.median`, `np.std`, `np.percentile`
3. `pd.read_csv`, `df.head()`, `df.info()`
4. Filter sederhana: `df[df["price"] > 20000]`
5. **Satu** latihan: jarak Euclidean

Selesai. `groupby` dipindah ke sesi 3 sebagai pemanasan EDA kalau waktu habis.

---

## 3. Ritme 3 jam (wajib dipakai)

```
08:00–08:35  Materi inti #1          (35 mnt)
08:35–08:45  BREAK — keluar ruangan  (10 mnt)
08:45–09:20  Praktik bersama #1      (35 mnt)
09:20–09:30  BREAK                   (10 mnt)
09:30–10:05  Materi inti #2          (35 mnt)
10:05–10:15  BREAK                   (10 mnt)
10:15–10:50  Latihan mandiri         (35 mnt)
10:50–11:00  Konsolidasi + preview   (10 mnt)
```

Total materi aktif **140 menit**, turun dari 180 menit penuh. Tiga break 10 menit
bukan kemewahan — itu yang mencegah peserta kehabisan energi di jam ketiga.

**Aturan satu konsep:** satu blok 35 menit = **satu** konsep. Kalau muncul konsep
kedua, tulis di papan sebagai "nanti" dan lanjut.

---

## 4. Tugas: bertingkat, bukan menumpuk

Setiap sesi, bagi tugas jadi tiga tingkat:

```markdown
### Wajib (dinilai) — selesai di kelas
Satu tugas, dikerjakan dengan didampingi.

### Tantangan (opsional) — boleh dibawa pulang
Satu tugas, untuk yang sudah selesai lebih cepat.

### Bonus (tidak dinilai)
Untuk yang ingin lebih. Tidak pernah diwajibkan.
```

**Aturan:** tidak ada tugas wajib yang harus dikerjakan di rumah. Kalau peserta
pulang dengan pekerjaan rumah, bebannya sudah salah.

Untuk sesi 2, contoh penerapan:

| Tingkat | Isi |
| :--- | :--- |
| Wajib | `hitung_euclidean(a, b)` — sudah ada di notebook |
| Tantangan | hitung jarak Euclidean 3 dimensi tanpa loop |
| Bonus | fungsi yang mengembalikan 3 jarak terdekat dari sekumpulan vektor |

Notebook saat ini sudah punya 3 latihan (1 numpy, 2 pandas) — **jangan ditambah**.
Kalau waktu kurang, kerjakan yang wajib saja; dua latihan pandas jadi tantangan.

---

## 5. Kalau peserta mulai kelelahan

Tanda: berhenti mengetik, menatap layar, bertanya "ini buat apa", mengeluh pusing.

Tindakan berurutan:

1. **Stop materi.** Tutup laptop, 5 menit jeda total.
2. Turunkan ke **satu** tugas wajib saja.
3. Ganti ke mode demo: fasilitator yang mengetik, peserta menyimak tanpa mengejar.
4. Tutup sesi lebih awal. Materi sisa jadi pemanasan sesi berikutnya.

Lebih baik satu sesi selesai 70% dengan peserta masih sehat, daripada 100% dengan
peserta sakit dan tidak masuk sesi berikutnya.

---

## 6. Cheat sheet = izin buka

`docs/cheatsheet_sintaks_offline.md` berisi sintaks 8 library.

Umumkan eksplisit di sesi 1:

> "Cheat sheet ini boleh dibuka saat latihan **dan saat lomba**. Lomba tidak menguji
> hafalan sintaks, tapi kemampuan memilih dan menerapkan metode."

Ini memindahkan beban dari menghafal ke memahami — dan langsung mengurangi keluhan
"terlalu banyak yang harus diingat".

---

## 7. Cek Lintas Sesi

| Sesi | Risiko beban | Tindakan |
| :---: | :--- | :--- |
| 2 | 6 tahap ML + Python + NumPy + Pandas | Keluarkan 6 tahap ke 1 slide penutup |
| 4 | 8+ konsep: IQR, Z-score, Pearson, ANOVA | ANOVA jadi **preview** saja, dipakai lagi di sesi 5 |
| 5 | Mini project 4 tugas / 100 poin / 2 jam | Turunkan ke 3 tugas, atau beri waktu 2 sesi |
| 11 | Regresi + K-Means + Neural Network + OpenCV | 4 topik dalam 3 jam — pecah, TF/OpenCV cukup demo |
| 14 | Mock exam 3–5 jam penuh | Pastikan sesi 11–13 sudah tuntas; kalau belum, potong scope mock |

---

## 8. Yang tidak boleh dikompromikan

Kalibrasi beban **bukan** mengurangi standar lomba:

- Portofolio tetap harus lulus `Restart & Run All` tanpa error
- Format `.csv` prediksi tetap divalidasi `validate_deliverables.py`
- Audit sterilisasi H-1 tetap dijalankan penuh
- 8 library tetap harus terpasang & lolos `verify_env_lks.py`

Yang dikurangi adalah **jumlah konsep baru per pertemuan** dan **tugas di luar kelas** —
bukan ketuntasan materi.
