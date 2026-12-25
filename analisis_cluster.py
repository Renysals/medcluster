import pandas as pd

# 1. Membaca hasil clustering
data = pd.read_csv("data/hasil_clustering.csv")

# 2. Menentukan fitur yang akan dianalisis
fitur = [
    "age_years",
    "height",
    "weight",
    "ap_hi",
    "ap_lo",
    "cholesterol",
    "gluc",
    "smoke",
    "alco",
    "active",
    "cardio"
]

# 3. Menghitung rata-rata setiap fitur berdasarkan cluster
hasil = data.groupby("cluster")[fitur].mean().round(2)

# 4. Menampilkan hasil analisis
print("=== RATA-RATA KARAKTERISTIK SETIAP CLUSTER ===")
print(hasil)

# 5. Menyimpan hasil analisis
hasil.to_csv("data/analisis_cluster.csv")

print("\nFile analisis_cluster.csv berhasil disimpan!")