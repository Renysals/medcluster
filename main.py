
import pandas as pd

# 1. Membaca dataset asli
data = pd.read_csv("data/cardio_train.csv", sep=";")

# 2. Mengubah umur dari hari menjadi tahun
data["age_years"] = (data["age"] / 365.25).round(1)

# 3. Menentukan kriteria pemeriksaan awal
kondisi_valid = (
    (data["height"] >= 120) &
    (data["height"] <= 220) &
    (data["weight"] >= 30) &
    (data["weight"] <= 200) &
    (data["ap_hi"] >= 60) &
    (data["ap_hi"] <= 250) &
    (data["ap_lo"] >= 30) &
    (data["ap_lo"] <= 150) &
    (data["ap_hi"] > data["ap_lo"])
)

# 4. Memisahkan data kandidat dan data yang perlu ditinjau
data_valid = data[kondisi_valid].copy()
data_periksa = data[~kondisi_valid].copy()

# 5. Menyimpan hasil pemeriksaan
data_valid.to_csv("data/cardio_clean_candidate.csv", index=False)
data_periksa.to_csv("data/cardio_need_review.csv", index=False)

# 6. Menampilkan hasil
print("=== HASIL PERSIAPAN DATA ===")
print("Total data asli:", len(data))
print("Data kandidat clustering:", len(data_valid))
print("Data perlu ditinjau:", len(data_periksa))

print("\n=== DATA KANDIDAT ===")
print(data_valid.head())

print("\nFile berhasil disimpan:")
print("1. data/cardio_clean_candidate.csv")
print("2. data/cardio_need_review.csv")
