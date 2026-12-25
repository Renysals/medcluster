import pandas as pd
from sklearn.cluster import KMeans

# 1. Membaca data yang sudah distandardisasi
data_scaled = pd.read_csv("data/cardio_scaled.csv")

# 2. Membaca data kandidat asli
data_asli = pd.read_csv("data/cardio_clean_candidate.csv")

# 3. Membuat model K-Means dengan 6 cluster
model = KMeans(
    n_clusters=6,
    random_state=42,
    n_init=10
)

# 4. Menentukan cluster setiap pasien
data_asli["cluster"] = model.fit_predict(data_scaled)

# 5. Menyimpan hasil clustering
data_asli.to_csv(
    "data/hasil_clustering.csv",
    index=False
)

# 6. Melihat jumlah anggota setiap cluster
print("=== JUMLAH ANGGOTA CLUSTER ===")
print(data_asli["cluster"].value_counts().sort_index())

print("\nFile hasil_clustering.csv berhasil disimpan!")