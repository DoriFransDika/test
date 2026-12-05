import pandas as pd # mengimpor library pandas untuk menggabungkan tabel

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1

data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dengan tabel produk berdasarkan id_produk memakai left join
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan hasilnya dengan kolom tertentu dari tabel toko berdasarkan id_toko
print(data.shape) # mencetak ukuran DataFrame gabungan (baris, kolom)
print(data[["tanggal", "nama_produk", "kategori", "kota", "qty", "total"]].head()) # mencetak 5 baris pertama untuk kolom-kolom utama hasil penggabungan
