import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1

df["total"] = df["qty"] * df["harga_satuan"] * (1 - df["diskon_pct"] / 100) # menghitung total transaksi per baris sebelum pembersihan data
total_kotor = df["total"].sum() # menjumlahkan seluruh total penjualan dari data mentah (kotor)
print(f"Total penjualan (data kotor): Rp{total_kotor:,.0f}") # mencetak total penjualan data kotor dengan pemisah ribuan
