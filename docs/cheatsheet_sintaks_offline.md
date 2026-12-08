# Cheatsheet Sintaks Offline — 8 Library Resmi LKS AI

Referensi ringkas ini dirancang untuk dibuka secara **luring (offline)** saat berlatih atau meninjau sintaks inti sebelum simulasi ujian.

---

## 1. NumPy (`import numpy as np`)

```python
import numpy as np

arr = np.array([10, 20, 30, 40])
mat = np.zeros((3, 4))
rng = np.arange(0, 10, 2)
lin = np.linspace(0, 1, 5)

# Statistik & agregasi
np.mean(arr); np.median(arr); np.std(arr); np.var(arr)
np.min(arr); np.max(arr); np.percentile(arr, [25, 50, 75])

# Transformasi & seleksi
arr.reshape(2, 2)
np.where(arr > 20, "Tinggi", "Rendah")
np.isnan(arr).sum()
```

---

## 2. Pandas (`import pandas as pd`)

```python
import pandas as pd

# Load & simpan data
df = pd.read_csv("datasets/raw/automobile.csv", na_values=["?", "NA", ""])
df.to_csv("datasets/processed/clean.csv", index=False)

# Inspeksi awal
df.head(5); df.tail(5); df.shape; df.info(); df.describe(include="all")
df.isnull().sum()
df.duplicated().sum()

# Seleksi & filtering
df["price"]
df[["make", "horsepower", "price"]]
df.loc[df["price"] > 15000, ["make", "price"]]
df.iloc[0:10, 0:5]

# Pembersihan dasar
df = df.drop_duplicates()
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["horsepower"] = df["horsepower"].fillna(df["horsepower"].median())
df["num-of-doors"] = df["num-of-doors"].fillna(df["num-of-doors"].mode()[0])

# Agregasi & nilai unik
df["make"].value_counts()
df.groupby("body-style")["price"].agg(["count", "mean", "median", "std"])
```

---

## 3. Matplotlib (`import matplotlib.pyplot as plt`)

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["price"].dropna(), bins=20, edgecolor="black")
ax.set_title("Distribusi Harga Mobil")
ax.set_xlabel("Harga (USD)")
ax.set_ylabel("Frekuensi")
plt.tight_layout()
plt.show()

# Scatter plot
plt.scatter(df["engine-size"], df["price"], alpha=0.7)
plt.xlabel("Engine Size"); plt.ylabel("Price")
plt.show()
```

---

## 4. Seaborn (`import seaborn as sns`)

```python
import seaborn as sns

sns.boxplot(data=df, x="body-style", y="price")
sns.histplot(data=df, x="price", kde=True)
sns.scatterplot(data=df, x="horsepower", y="price", hue="fuel-type")

# Heatmap korelasi
corr = df.select_dtypes(include="number").corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
```

---

## 5. SciPy (`from scipy import stats`)

```python
from scipy import stats

# Z-Score untuk deteksi outlier
z_scores = np.abs(stats.zscore(df["price"].dropna()))
outliers = df["price"].dropna()[z_scores > 3]

# Korelasi Pearson & p-value
r, p_val = stats.pearsonr(df["engine-size"], df["price"])

# One-Way ANOVA antar kategori
groups = [g["price"].dropna().values for _, g in df.groupby("drive-wheels")]
f_stat, p_value = stats.f_oneway(*groups)
```

---

## 6. Scikit-Learn (`sklearn`)

### Split, Pipeline, & Preprocessing (Bebas Data Leakage)
```python
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

num_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore")),
])
preprocessor = ColumnTransformer([
    ("num", num_pipe, num_cols),
    ("cat", cat_pipe, cat_cols),
])
```

### Pemodelan (KNN, Regresi Linear, K-Means)
```python
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans

# KNN Klasifikasi (Fokus Utama LKS)
clf = Pipeline([
    ("prep", preprocessor),
    ("knn", KNeighborsClassifier(n_neighbors=5, weights="distance", metric="euclidean")),
])
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

# Regresi Linear
reg = LinearRegression().fit(X_train_scaled, y_train_reg)
y_hat = reg.predict(X_test_scaled)

# K-Means Clustering
km = KMeans(n_clusters=3, n_init=10, random_state=42)
clusters = km.fit_predict(X_scaled)
inertia = km.inertia_
```

### Evaluasi Metrik
```python
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report,
    mean_squared_error, mean_absolute_error, r2_score, silhouette_score
)

print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
mse = mean_squared_error(y_test_reg, y_hat)
rmse = np.sqrt(mse)
r2 = r2_score(y_test_reg, y_hat)
```

---

## 7. TensorFlow (`import tensorflow as tf`)

```python
import tensorflow as tf
from tensorflow import keras

tf.random.set_seed(42)

model = keras.Sequential([
    keras.layers.Input(shape=(n_features,)),
    keras.layers.Dense(32, activation="relu"),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(16, activation="relu"),
    keras.layers.Dense(1, activation="sigmoid"),  # binary classification
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
history = model.fit(X_train, y_train, validation_split=0.2, epochs=20, batch_size=16, verbose=0)
loss, acc = model.evaluate(X_test, y_test, verbose=0)
```

---

## 8. OpenCV (`import cv2`)

```python
import cv2

img = cv2.imread("gambar.jpg")                      # Format BGR
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)          # Konversi ke RGB untuk Matplotlib
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)        # Grayscale
resized = cv2.resize(gray, (128, 128))              # Resize
blur = cv2.GaussianBlur(gray, (5, 5), 0)            # Denoising
edges = cv2.Canny(blur, 50, 150)                    # Deteksi tepi
cv2.imwrite("output_edges.png", edges)
```

---

## Tips Darurat Saat Offline

Gunakan dokumentasi bawaan Python langsung di sel Jupyter/terminal:
```python
help(KNeighborsClassifier)
dir(KNeighborsClassifier)
```
