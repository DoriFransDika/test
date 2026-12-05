import pandas as pd # mengimpor library pandas untuk analisis data produk
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik batang horizontal

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dan produk dari langkah 2
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan dengan data toko dari langkah 2

top5 = data.groupby("nama_produk")["total"].sum().nlargest(5) # menghitung total pendapatan per produk lalu mengambil 5 produk terbesar
print((top5 / 1e6).round(2)) # mencetak 5 produk terlaris beserta pendapatannya dalam juta Rp (2 desimal)

plt.figure(figsize=(7.5, 3.4)) # membuat kanvas grafik berukuran 7.5 x 3.4 inci
plt.barh(top5.index[::-1], top5.values[::-1] / 1e6, color="#C55A11") # menggambar batang horizontal terbalik agar produk terbesar berada di paling atas
plt.title("Lima produk dengan pendapatan terbesar 2025") # memberi judul grafik batang
plt.xlabel("Juta Rp") # memberi label sumbu X dalam juta rupiah
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik ke layar
