import pandas as pd # mengimpor library pandas untuk mengolah data pivot
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk mengatur dan menampilkan grafik

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dan produk dari langkah 2
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan dengan data toko dari langkah 2
data["bulan"] = data["tanggal"].dt.to_period("M").astype(str) # mengekstrak kolom bulan dari langkah 5
pv = data.pivot_table(index="bulan", columns="kota", values="total", aggfunc="sum") # membuat tabel pivot dari langkah 5

ax = (pv / 1e6).plot(figsize=(7.5, 3.8), marker="o") # menggambar grafik garis multi-seri dari tabel pivot dalam satuan juta Rp
ax.set_title("Pendapatan bulanan per kota toko") # mengatur judul grafik garis
ax.set_ylabel("Juta Rp") # mengatur label sumbu Y dalam satuan juta rupiah
ax.set_xlabel("") # mengosongkan label sumbu X karena nama bulan sudah jelas
ax.grid(alpha=0.3) # menambahkan garis kisi tipis dengan transparansi 0.3
plt.xticks(rotation=45) # memutar label bulan di sumbu X sebesar 45 derajat agar tidak bertumpuk
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik tren ke layar
