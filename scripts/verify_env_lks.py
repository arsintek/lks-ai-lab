"""
verify_env_lks.py
=================
Utilitas audit otomatis H-1 LKS SMK Artificial Intelligence (KKA) Kabupaten Semarang 2027
(PT Arsindo Solusi Teknologi / https://github.com/arsintek/lks-ai-lab).

Memverifikasi:
1. Spesifikasi dasar perangkat (Python 64-bit, ruang disk kosong min. 20 GB).
2. Instalasi tepat 8 library resmi LKS (Kisi-Kisi Hal. 8) + Jupyter.
3. Deteksi paket SDK AI Generatif eksternal yang sebaiknya dihapus sebelum audit H-1.

Penggunaan:
    python scripts/verify_env_lks.py
    python scripts/verify_env_lks.py --strict-extras
"""

from __future__ import annotations

import argparse
import importlib
import importlib.metadata
import platform
import shutil
import struct
import sys
from pathlib import Path
from typing import List, Tuple

OFFICIAL_LIBRARIES: List[Tuple[str, str, str]] = [
    # (nama_pip, nama_import, deskripsi_kisi_kisi)
    ("numpy", "numpy", "Operasi numerik"),
    ("pandas", "pandas", "Import dan manipulasi dataset"),
    ("matplotlib", "matplotlib", "Exploratory Data Analysis / Grafik dasar"),
    ("seaborn", "seaborn", "Visualisasi data"),
    ("scipy", "scipy", "Statistik (Z-Score, ANOVA) dan fungsi lainnya"),
    ("scikit-learn", "sklearn", "Machine Learning (KNN/Regresi/K-Means), Text Mining & Preprocessing"),
    ("tensorflow", "tensorflow", "Deep Learning / Neural Networks"),
    ("opencv-python", "cv2", "Bekerja dengan gambar (Computer Vision)"),
]

JUPYTER_PACKAGES: List[Tuple[str, str, str]] = [
    ("jupyter", "jupyter_core", "IDE / Notebook interaktif offline"),
]

PROHIBITED_AI_HELPERS = [
    "openai",
    "anthropic",
    "google-generativeai",
    "google-genai",
    "langchain",
]


def check_package(pip_name: str, import_name: str) -> Tuple[bool, str]:
    try:
        mod = importlib.import_module(import_name)
        try:
            version = importlib.metadata.version(pip_name)
        except importlib.metadata.PackageNotFoundError:
            version = getattr(mod, "__version__", "unknown")
        return True, str(version)
    except Exception as exc:  # noqa: BLE001
        return False, f"TIDAK TERPASANG ({type(exc).__name__})"


def check_hardware_info() -> Tuple[int, float]:
    arch_bits = struct.calcsize("P") * 8
    usage = shutil.disk_usage(Path.cwd())
    free_gb = usage.free / (1024 ** 3)
    return arch_bits, free_gb


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit Environment 8 Library Resmi LKS AI (KKA) Kab. Semarang 2027"
    )
    parser.add_argument(
        "--strict-extras",
        action="store_true",
        help="Gagal jika ditemukan SDK AI Generatif eksternal terpasang",
    )
    args = parser.parse_args()

    arch_bits, free_gb = check_hardware_info()
    vscode_found = shutil.which("code") is not None

    print("=" * 78)
    print("AUDIT ENVIRONMENT H-1 — LKS SMK ARTIFICIAL INTELLIGENCE (KKA) 2027")
    print("PT Arsindo Solusi Teknologi | https://github.com/arsintek/lks-ai-lab")
    print("=" * 78)
    print(f"Python Version : {platform.python_version()} ({arch_bits}-bit) -> {sys.executable}")
    print(f"Platform       : {platform.system()} {platform.release()}")
    print(f"Disk Kosong    : {free_gb:.1f} GB ({'OK >= 20 GB' if free_gb >= 20 else 'PERHATIAN < 20 GB'})")
    print(f"VS Code CLI    : {'TERDETEKSI' if vscode_found else 'Tidak di PATH (cek manual)'}")
    print("-" * 78)
    print(f"{'No':<4} {'Library (pip)':<16} {'Import':<14} {'Status':<8} {'Versi / Catatan'}")
    print("-" * 78)

    passed_official = 0
    for idx, (pip_name, import_name, _role) in enumerate(OFFICIAL_LIBRARIES, start=1):
        ok, info = check_package(pip_name, import_name)
        status = "PASS" if ok else "FAIL"
        if ok:
            passed_official += 1
        print(f"{idx:<4} {pip_name:<16} {import_name:<14} {status:<8} {info}")

    print("-" * 78)
    jupyter_ok = False
    for pip_name, import_name, _role in JUPYTER_PACKAGES:
        ok, info = check_package(pip_name, import_name)
        jupyter_ok = ok
        status = "PASS" if ok else "FAIL"
        print(f"{'+':<4} {pip_name:<16} {import_name:<14} {status:<8} {info}")

    found_prohibited = []
    for pkg in PROHIBITED_AI_HELPERS:
        try:
            ver = importlib.metadata.version(pkg)
            found_prohibited.append(f"{pkg}=={ver}")
        except importlib.metadata.PackageNotFoundError:
            pass

    print("=" * 78)
    print(
        f"Ringkasan Resmi: {passed_official}/{len(OFFICIAL_LIBRARIES)} library resmi terpasang "
        f"| Jupyter: {'PASS' if jupyter_ok else 'FAIL'}"
    )

    if found_prohibited:
        print(
            "[PERINGATAN STERILISASI H-1] Ditemukan paket SDK AI Generatif eksternal:",
            ", ".join(found_prohibited),
        )
        print("Wajib uninstall sebelum pemeriksaan & berita acara kesesuaian komputer H-1.")

    if passed_official == len(OFFICIAL_LIBRARIES) and jupyter_ok:
        if args.strict_extras and found_prohibited:
            print("[FAIL] Audit ketat gagal karena paket AI eksternal masih terpasang.")
            return 2
        print("[READY] Environment siap 100% untuk praktik & ujian offline LKS AI 2027!")
        return 0

    print("[BELUM SIAP] Instal paket yang kurang dengan: pip install -r requirements.txt")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
