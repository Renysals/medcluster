import pandas as pd
import matplotlib.pyplot as plt

# 1. Membaca data hasil clustering
data = pd.read_csv("data/hasil_clustering.csv")

# 2. Menghitung rata-rata setiap cluster
hasil = data.groupby("cluster").mean(numeric_only=True)

# 3. Grafik tekanan darah sistolik
plt.figure(figsize=(8, 5))
hasil["ap_hi"].plot(kind="bar")
plt.title("Rata-rata Tekanan Darah Sistolik per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Tekanan Darah Sistolik")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("data/grafik_tekanan_darah.png")
plt.show()

# 4. Grafik proporsi cardio
plt.figure(figsize=(8, 5))
hasil["cardio"].plot(kind="bar")
plt.title("Proporsi Cardio per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Proporsi Cardio")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("data/grafik_cardio.png")
plt.show()

print("Grafik berhasil disimpan!")