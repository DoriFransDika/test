import pandas as pd # mengimpor library pandas untuk menghitung korelasi dan agregasi diskon

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat data transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan tabel dari langkah 1

print("Korelasi diskon vs qty:", round(data["diskon_pct"].corr(data["qty"]), 3)) # menghitung dan mencetak korelasi Pearson antara persen diskon dan jumlah beli
print(data.groupby("diskon_pct")["qty"].agg(["mean", "count"]).round(2)) # mencetak rata-rata qty dan jumlah transaksi untuk setiap tingkat diskon
