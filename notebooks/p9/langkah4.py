import pandas as pd # mengimpor library pandas untuk agregasi groupby

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dan produk dari langkah 2
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan dengan data toko dari langkah 2
data["laba"] = data["total"] - data["qty"] * data["harga_modal"] # menghitung kolom laba dari langkah 3

kat = (data.groupby("kategori") # mengelompokkan data berdasarkan kolom kategori produk
           .agg(pendapatan=("total", "sum"), laba=("laba", "sum"), transaksi=("id_transaksi", "count")) # menghitung total pendapatan, total laba, dan jumlah transaksi tiap kategori
           .sort_values("pendapatan", ascending=False)) # mengurutkan hasil dari pendapatan terbesar ke terkecil
kat["margin_%"] = (kat["laba"] / kat["pendapatan"] * 100).round(1) # menghitung persentase margin laba per kategori dibulatkan 1 desimal
print((kat.assign(pendapatan=kat["pendapatan"] / 1e6, laba=kat["laba"] / 1e6)).round(1)) # mencetak ringkasan dengan pendapatan dan laba dikonversi ke juta Rp
