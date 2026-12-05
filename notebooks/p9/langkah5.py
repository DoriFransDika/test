import pandas as pd # mengimpor library pandas untuk membuat pivot table

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dan produk dari langkah 2
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan dengan data toko dari langkah 2

data["bulan"] = data["tanggal"].dt.to_period("M").astype(str) # mengekstrak periode tahun-bulan (YYYY-MM) dari kolom tanggal sebagai string
pv = data.pivot_table(index="bulan", columns="kota", values="total", aggfunc="sum") # membuat tabel pivot total pendapatan dengan baris bulan dan kolom kota
print((pv / 1e6).round(1)) # mencetak tabel pivot dalam satuan juta rupiah dibulatkan 1 desimal
