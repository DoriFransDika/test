import pandas as pd # mengimpor library pandas untuk mengolah tabel
import numpy as np # mengimpor library numpy untuk memakai fungsi np.where

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat tabel transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = (trx.merge(produk, on="id_produk", how="left") # menggabungkan transaksi dan produk dari langkah 2
           .merge(toko[["id_toko", "nama_toko", "kota"]], on="id_toko", how="left")) # menggabungkan dengan data toko dari langkah 2

data["laba"] = data["total"] - data["qty"] * data["harga_modal"] # menghitung laba tiap baris sebagai selisih total penjualan dan modal (qty * harga_modal)
data["besar"] = np.where(data["total"] >= 100000, "Ya", "Tidak") # menandai transaksi bernilai >= 100000 sebagai "Ya" dan lainnya "Tidak"
print("Total laba :", f"Rp{data['laba'].sum():,.0f}") # mencetak total keseluruhan laba dengan format pemisah ribuan
print("Margin laba :", f"{data['laba'].sum() / data['total'].sum() * 100:.1f}%") # menghitung dan mencetak persentase margin laba keseluruhan
print(data["besar"].value_counts()) # menghitung jumlah transaksi kategori besar ("Ya") dan bukan ("Tidak")
