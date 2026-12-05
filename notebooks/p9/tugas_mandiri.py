import pandas as pd

# 1. Memuat file transaksi_bersih.csv dan toko.csv
trx = pd.read_csv("transaksi_bersih.csv")
toko = pd.read_csv("toko.csv")

# 2. Menggabungkan tabel transaksi dengan toko berdasarkan id_toko untuk mengambil kolom kota
data = trx.merge(toko[["id_toko", "kota"]], on="id_toko", how="left")

# 3. Membuat ringkasan total pendapatan per metode_bayar per kota dengan pivot_table
pv = data.pivot_table(index="metode_bayar", columns="kota", values="total", aggfunc="sum")

print("=== TOTAL PENDAPATAN (RUPIAH PENUH) ===")
print(pv.round(0))

print("\n=== TOTAL PENDAPATAN (JUTA RP) ===")
print((pv / 1e6).round(2))
