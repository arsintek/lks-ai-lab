"""
validate_deliverables.py
========================
Utilitas otomatis mentor & peserta untuk memvalidasi luaran LKS Modul D:
1. Validasi format file prediksi .csv (kolom, jumlah baris, bebas NaN, bebas index).
2. Uji eksekusi Clean Run skrip Python (.py) via subprocess (exit code 0 & runtime).

Contoh Penggunaan:
    python scripts/validate_deliverables.py --csv datasets/submissions/sample_submission.csv
    python scripts/validate_deliverables.py --script 04_modul_d_evaluasi_presentasi/02_template_clean_run.py
    python scripts/validate_deliverables.py \\
        --csv datasets/submissions/sample_submission.csv \\
        --expected-cols id,predicted_class,predicted_price \\
        --expected-rows 40 \\
        --script 04_modul_d_evaluasi_presentasi/02_template_clean_run.py
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
import time
from pathlib import Path
from typing import List, Optional


MISSING_TOKENS = {"", "na", "nan", "null", "none", "?"}


def validate_csv(
    csv_path: Path,
    expected_cols: Optional[List[str]] = None,
    expected_rows: Optional[int] = None,
) -> bool:
    print(f"\n[1] VALIDASI FILE CSV: {csv_path}")
    errors: List[str] = []

    if not csv_path.exists():
        print(f"    [FAIL] File tidak ditemukan: {csv_path}")
        return False

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration:
            print("    [FAIL] File CSV kosong!")
            return False

        rows = list(reader)

    print(f"    - Kolom ditemukan : {header}")
    print(f"    - Jumlah baris    : {len(rows)}")

    if any(col.strip() == "" or col.startswith("Unnamed:") for col in header):
        errors.append("Terdeteksi kolom indeks tidak diinginkan (Unnamed / kosong). Gunakan index=False!")

    if expected_cols is not None and header != expected_cols:
        errors.append(f"Nama/urutan kolom tidak cocok. Diharapkan: {expected_cols}")

    if len(rows) == 0:
        errors.append("File CSV tidak memiliki baris data prediksi.")
    elif expected_rows is not None and len(rows) != expected_rows:
        errors.append(f"Jumlah baris ({len(rows)}) tidak cocok dengan target ({expected_rows}).")

    nan_cells = 0
    bad_width = 0
    for row_idx, row in enumerate(rows, start=2):
        if len(row) != len(header):
            bad_width += 1
            continue
        for cell in row:
            if cell.strip().lower() in MISSING_TOKENS:
                nan_cells += 1

    if bad_width > 0:
        errors.append(f"Terdapat {bad_width} baris dengan jumlah kolom tidak konsisten.")
    if nan_cells > 0:
        errors.append(f"Ditemukan {nan_cells} sel kosong / NaN / '?' pada hasil prediksi!")

    if errors:
        for err in errors:
            print(f"    [FAIL] {err}")
        return False

    print("    [PASS] Format CSV valid, 0 missing values, dan sesuai standar juri!")
    return True


def validate_clean_run(script_path: Path, timeout_sec: int = 120) -> bool:
    print(f"\n[2] UJI CLEAN RUN SKRIP PYTHON: {script_path}")
    if not script_path.exists():
        print(f"    [FAIL] Skrip tidak ditemukan: {script_path}")
        return False

    start = time.perf_counter()
    try:
        proc = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            check=False,
        )
    except subprocess.TimeoutExpired:
        print(f"    [FAIL] Eksekusi melebihi batas waktu ({timeout_sec} detik).")
        return False

    elapsed = time.perf_counter() - start
    print(f"    - Exit Code : {proc.returncode}")
    print(f"    - Durasi    : {elapsed:.2f} detik")

    if proc.returncode != 0:
        print("    [FAIL] Skrip berhenti dengan error:")
        stderr_preview = (proc.stderr or proc.stdout).strip().splitlines()[-15:]
        for line in stderr_preview:
            print(f"      | {line}")
        return False

    print("    [PASS] Skrip lulus uji Clean Run (exit code 0)!")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validator Deliverable LKS AI (.csv prediksi & Clean Run .py)"
    )
    parser.add_argument("--csv", type=Path, help="Path file prediksi .csv yang akan divalidasi")
    parser.add_argument(
        "--expected-cols",
        type=str,
        default=None,
        help="Daftar nama kolom wajib dipisahkan koma, misal: id,predicted_class,predicted_price",
    )
    parser.add_argument(
        "--expected-rows",
        type=int,
        default=None,
        help="Jumlah baris prediksi yang diharapkan (tidak termasuk header)",
    )
    parser.add_argument("--script", type=Path, help="Path skrip .py untuk uji eksekusi Clean Run")
    parser.add_argument("--timeout", type=int, default=120, help="Batas waktu eksekusi skrip (detik)")
    args = parser.parse_args()

    if not args.csv and not args.script:
        parser.print_help()
        return 2

    all_ok = True
    if args.csv:
        cols = [c.strip() for c in args.expected_cols.split(",")] if args.expected_cols else None
        all_ok &= validate_csv(args.csv, expected_cols=cols, expected_rows=args.expected_rows)

    if args.script:
        all_ok &= validate_clean_run(args.script, timeout_sec=args.timeout)

    print("\n" + "=" * 64)
    if all_ok:
        print("HASIL AKHIR VALIDASI DELIVERABLE: [PASS]")
        return 0
    print("HASIL AKHIR VALIDASI DELIVERABLE: [FAIL]")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
