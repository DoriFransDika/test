import pandas as pd # mengimpor library pandas untuk menghitung rata-rata pendapatan per hari
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik batang cerita

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat data transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan tabel dari langkah 1
data["hari"] = data["tanggal"].dt.dayofweek # mengekstrak indeks hari dari langkah 1
nama_hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"] # daftar singkatan nama hari dari langkah 2
harian = data.groupby([data["tanggal"].dt.date, "hari"])["total"].sum().reset_index() # agregasi total harian dari langkah 2
rata_hari = harian.groupby("hari")["total"].mean() / 1e3 # rata-rata harian dalam ribu Rp dari langkah 2
rata_hari.index = nama_hari # mengatur indeks singkatan hari dari langkah 2

warna = ["#BFBFBF"] * 7 # menyiapkan 7 warna abu-abu netral untuk semua batang grafik
warna[int(rata_hari.values.argmax())] = "#C55A11" # menyorot batang dengan nilai rata-rata tertinggi memakai warna oranye tua
plt.figure(figsize=(7.5, 3.5)) # membuat kanvas grafik berukuran 7.5 x 3.5 inci
plt.bar(rata_hari.index, rata_hari.values, color=warna) # menggambar grafik batang dengan pewarnaan sorotan
lengkap = dict(zip(nama_hari, ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"])) # kamus konversi singkatan hari ke nama hari lengkap
plt.title(f"{lengkap[rata_hari.idxmax()]} adalah hari dengan pendapatan rata-rata tertinggi") # membuat judul grafik otomatis berupa temuan utama
plt.ylabel("Rata-rata pendapatan harian (ribu Rp)") # memberi label sumbu Y dalam ribu rupiah
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik cerita ke layar
