"""
02_template_clean_run_latihan.py
================================
Versi Latihan Fill-in-the-Blank dari 02_template_clean_run.py.
Lengkapi semua bagian bertanda `____` berdasarkan komentar `# TODO` dan `# Hint:`!

Target Clean Run:
    python 04_modul_d_evaluasi_presentasi/02_template_clean_run_latihan.py
Harus berjalan dari awal sampai akhir dengan 0 Error dan menghasilkan file .csv valid.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
from typing import List, Tuple

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


RANDOM_STATE = 42
NUMERIC_FEATURES = [
    "wheel-base",
    "length",
    "width",
    "curb-weight",
    "engine-size",
    "horsepower",
    "city-mpg",
    "highway-mpg",
]
CATEGORICAL_FEATURES = ["fuel-type", "aspiration", "body-style", "drive-wheels"]


def load_automobile_dataset(csv_path: Path) -> Tuple[np.ndarray, np.ndarray, List[str]]:
    """Memuat dataset automobile.csv dan membentuk target kelas harga 3-tier."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {csv_path}")

    raw_rows: List[dict] = []
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            price_str = (row.get("price") or "").strip()
            if price_str in ("", "?", "NA", "nan"):
                continue
            raw_rows.append(row)

    prices = np.array([float(r["price"]) for r in raw_rows], dtype=float)
    # TODO 1: Hitung batas kuantil 1/3 (0.333) dan 2/3 (0.667) dari array `prices`
    # Hint: Gunakan np.quantile(prices, [0.333, 0.667])
    q33, q66 = np.____(prices, [0.333, 0.667])

    def price_to_class(val: float) -> str:
        if val <= q33:
            return "Ekonomis"
        if val <= q66:
            return "Menengah"
        return "Premium"

    feature_names = NUMERIC_FEATURES + CATEGORICAL_FEATURES
    x_data = []
    y_data = []

    for row, price_val in zip(raw_rows, prices):
        feat_row = []
        for col in NUMERIC_FEATURES:
            val = (row.get(col) or "").strip()
            feat_row.append(np.nan if val in ("", "?", "NA") else float(val))
        for col in CATEGORICAL_FEATURES:
            val = (row.get(col) or "").strip()
            feat_row.append("missing" if val in ("", "?", "NA") else val)
        x_data.append(feat_row)
        y_data.append(price_to_class(price_val))

    return np.array(x_data, dtype=object), np.array(y_data), feature_names


def build_knn_pipeline(n_neighbors: int = 5) -> Pipeline:
    """Membangun Pipeline Scikit-Learn bebas data leakage untuk klasifikasi KNN."""
    num_indices = list(range(len(NUMERIC_FEATURES)))
    cat_indices = list(
        range(len(NUMERIC_FEATURES), len(NUMERIC_FEATURES) + len(CATEGORICAL_FEATURES))
    )

    # TODO 2: Lengkapi Pipeline numerik (SimpleImputer strategy="median" + StandardScaler)
    # Hint: SimpleImputer(strategy="median") dan StandardScaler()
    num_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy=____)),
            ("scaler", ____()),
        ]
    )

    # TODO 3: Lengkapi Pipeline kategorikal (SimpleImputer strategy="most_frequent" + OneHotEncoder)
    # Hint: SimpleImputer(strategy="most_frequent") dan OneHotEncoder(handle_unknown="ignore")
    cat_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy=____)),
            ("encoder", ____(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", num_pipeline, num_indices),
            ("cat", cat_pipeline, cat_indices),
        ]
    )

    # TODO 4: Gabungkan preprocessor dengan KNeighborsClassifier(n_neighbors=n_neighbors, weights="distance", metric="euclidean")
    # Hint: Gunakan KNeighborsClassifier
    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                ____(
                    n_neighbors=n_neighbors,
                    weights="distance",
                    metric="euclidean",
                ),
            ),
        ]
    )


def export_predictions(output_path: Path, predictions: np.ndarray) -> None:
    """Menyimpan hasil prediksi ke file .csv sesuai standar validasi juri."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        # TODO 5: Tulis header kolom ["id", "predicted_class"] lalu tiap baris [idx, str(pred)]
        # Hint: writer.writerow(["id", "predicted_class"])
        writer.____(["id", "predicted_class"])
        for idx, pred in enumerate(predictions, start=1):
            writer.writerow([idx, str(pred)])


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Clean Run Pipeline Klasifikasi Harga Mobil (LKS AI Modul D)"
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=repo_root / "datasets" / "raw" / "automobile.csv",
        help="Path menuju dataset automobile.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "datasets" / "processed" / "prediksi_clean_run.csv",
        help="Path file .csv luaran prediksi",
    )
    parser.add_argument("--k", type=int, default=7, help="Jumlah tetangga KNN (K)")
    args = parser.parse_args()

    print("=" * 64)
    print("LKS AI - CLEAN RUN EXECUTION (KNN KLASIFIKASI HARGA MOBIL)")
    print("=" * 64)

    X, y, _ = load_automobile_dataset(args.data)
    print(f"[INFO] Jumlah sampel valid : {len(y)}")

    # TODO 6: Lakukan train_test_split 80/20 dengan random_state=RANDOM_STATE dan stratify=y
    # Hint: train_test_split(X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y)
    X_train, X_test, y_train, y_test = ____(
        X, y, test_size=____, random_state=RANDOM_STATE, stratify=____
    )
    print(f"[INFO] Train/Test split    : {len(y_train)} / {len(y_test)}")

    model = build_knn_pipeline(n_neighbors=args.k)

    # TODO 7: Evaluasi 5-Fold StratifiedKFold dengan cross_val_score (scoring="f1_macro")
    # Hint: StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE) dan cross_val_score(...)
    cv = ____(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_scores = ____(model, X_train, y_train, cv=cv, scoring="f1_macro")
    print(
        f"[INFO] 5-Fold CV F1-Macro  : {cv_scores.mean():.4f} +/- {cv_scores.std():.4f}"
    )

    # TODO 8: Latih model (.fit) pada X_train, y_train dan prediksi (.predict) pada X_test
    # Hint: model.fit(X_train, y_train) dan model.predict(X_test)
    model.____(X_train, y_train)
    y_pred = model.____(X_test)

    # TODO 9: Hitung accuracy, precision_macro, recall_macro, dan f1_macro
    # Hint: accuracy_score, precision_score, recall_score, f1_score
    acc = ____(y_test, y_pred)
    prec = ____(y_test, y_pred, average="macro", zero_division=0)
    rec = ____(y_test, y_pred, average="macro", zero_division=0)
    f1 = ____(y_test, y_pred, average="macro", zero_division=0)

    if any(math.isnan(v) for v in (acc, prec, rec, f1)):
        raise ValueError("Metrik evaluasi mengandung NaN!")

    print("\n--- Evaluasi Data Uji (Test Set) ---")
    print(f"Accuracy        : {acc:.4f}")
    print(f"Precision Macro : {prec:.4f}")
    print(f"Recall Macro    : {rec:.4f}")
    print(f"F1-Score Macro  : {f1:.4f}")
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    export_predictions(args.output, y_pred)
    print(f"[OK] Hasil prediksi diekspor ke: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
