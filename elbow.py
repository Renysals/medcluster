
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Membaca data yang sudah distandardisasi
data = pd.read_csv("data/cardio_scaled.csv")

# 2. Menentukan rentang jumlah cluster
rentang_k = range(2, 9)

inertia_values = []
silhouette_values = []

# 3. Melakukan percobaan K-Means
for k in rentang_k:
    print(f"Menguji K = {k}...")

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(data)

    # Menghitung inertia
    inertia_values.append(model.inertia_)

    # Menghitung Silhouette Score menggunakan sampel
    score = silhouette_score(
        data,
        labels,
        sample_size=5000,
        random_state=42
    )

    silhouette_values.append(score)

# 4. Menampilkan hasil perhitungan
print("\n=== HASIL EVALUASI ===")

for k, inertia, silhouette in zip(
    rentang_k, inertia_values, silhouette_values
):
    print(
        f"K={k} | "
        f"Inertia={inertia:.2f} | "
        f"Silhouette Score={silhouette:.4f}"
    )

# 5. Membuat grafik Elbow Method
plt.figure(figsize=(8, 5))
plt.plot(list(rentang_k), inertia_values, marker="o")
plt.title("Elbow Method - K-Means")
plt.xlabel("Jumlah Cluster (K)")
plt.ylabel("Inertia")
plt.xticks(list(rentang_k))
plt.grid(True)
plt.savefig("data/elbow_method.png")
plt.show()

# 6. Membuat grafik Silhouette Score
plt.figure(figsize=(8, 5))
plt.plot(list(rentang_k), silhouette_values, marker="o")
plt.title("Silhouette Score - K-Means")
plt.xlabel("Jumlah Cluster (K)")
plt.ylabel("Silhouette Score")
plt.xticks(list(rentang_k))
plt.grid(True)
plt.savefig("data/silhouette_score.png")
plt.show()
