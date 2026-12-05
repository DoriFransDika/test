import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi dari langkah 1

print(df["qty"].describe()) # menampilkan ringkasan statistik kolom qty (count, mean, std, min, kuartil, max)
print("qty <= 0 :", (df["qty"] <= 0).sum(), "baris") # menghitung jumlah baris dengan nilai qty nol atau negatif
print("qty > 100 :", (df["qty"] > 100).sum(), "baris") # menghitung jumlah baris dengan nilai qty lebih dari 100 (tidak wajar)
