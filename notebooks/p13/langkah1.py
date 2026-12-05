import pandas as pd # mengimpor library pandas untuk memuat dan menggabungkan dataset
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk visualisasi grafik
import seaborn as sns # mengimpor library seaborn untuk visualisasi statistik seperti heatmap

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # membaca transaksi_bersih.csv dengan kolom tanggal sebagai datetime
produk = pd.read_csv("produk.csv") # membaca tabel referensi produk
toko = pd.read_csv("toko.csv") # membaca tabel referensi toko
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan transaksi dengan produk dan kota toko
data["laba"] = data["total"] - data["qty"] * data["harga_modal"] # menghitung laba bersih per baris transaksi
data["hari"] = data["tanggal"].dt.dayofweek  # 0 = Senin (mengekstrak angka hari dalam seminggu dari kolom tanggal)
print(data.shape) # mencetak ukuran DataFrame gabungan (baris, kolom)
