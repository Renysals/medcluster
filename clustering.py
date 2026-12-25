
import pandas as pd
from sklearn.preprocessing import StandardScaler

# 1. Membaca data kandidat
data = pd.read_csv("data/cardio_clean_candidate.csv")

# 2. Memilih fitur untuk clustering
fitur = [
    "age_years",
    "gender",
    "height",
    "weight",
    "ap_hi",
    "ap_lo",
    "cholesterol",
    "gluc",
    "smoke",
    "alco",
    "active"
]

X = data[fitur]

# 3. Melakukan standardisasi
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Mengubah hasil standardisasi menjadi DataFrame
data_scaled = pd.DataFrame(X_scaled, columns=fitur)

# 5. Menampilkan hasil
print("=== FITUR CLUSTERING ===")
print(X.head())

print("\n=== HASIL STANDARDISASI ===")
print(data_scaled.head())

print("\n=== UKURAN DATA ===")
print(data_scaled.shape)

# 6. Menyimpan hasil standardisasi
data_scaled.to_csv("data/cardio_scaled.csv", index=False)

print("\nFile cardio_scaled.csv berhasil disimpan!")
