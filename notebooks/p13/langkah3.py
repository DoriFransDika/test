import pandas as pd # mengimpor library pandas untuk agregasi profitabilitas kategori

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat data transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan tabel dari langkah 1
data["laba"] = data["total"] - data["qty"] * data["harga_modal"] # menghitung laba per transaksi dari langkah 1

kat = data.groupby("kategori").agg(pendapatan=("total", "sum"), laba=("laba", "sum")) # menghitung total pendapatan dan laba per kategori produk
kat["margin_%"] = (kat["laba"] / kat["pendapatan"] * 100).round(1) # menghitung persentase margin laba per kategori dibulatkan 1 desimal
kat = kat.sort_values("laba", ascending=False) # mengurutkan kategori dari perolehan laba terbesar ke terkecil
print((kat.assign(pendapatan=kat["pendapatan"] / 1e6, laba=kat["laba"] / 1e6)).round(1)) # mencetak ringkasan dalam satuan juta Rp beserta marginnya
