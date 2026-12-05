import pandas as pd # mengimpor library pandas untuk menghitung matriks korelasi
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk mengatur dan menampilkan grafik
import seaborn as sns # mengimpor library seaborn untuk menggambar heatmap korelasi

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat data transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan tabel dari langkah 1
data["laba"] = data["total"] - data["qty"] * data["harga_modal"] # menghitung laba per transaksi dari langkah 1

plt.figure(figsize=(5.5, 4.2)) # membuat kanvas grafik berukuran 5.5 x 4.2 inci
sns.heatmap(data[["qty", "harga_satuan", "diskon_pct", "total", "laba"]].corr(), annot=True, fmt=".2f", cmap="Blues", vmin=-1, vmax=1) # menggambar heatmap korelasi dengan angka 2 desimal, palet biru, dan rentang -1 s.d. 1
plt.title("Korelasi antarvariabel transaksi") # memberi judul heatmap
plt.tight_layout() # merapikan tata letak agar label sumbu tidak terpotong
plt.show() # menampilkan grafik heatmap ke layar
