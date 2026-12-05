import pandas as pd # mengimpor library pandas untuk mengolah tabel data
import numpy as np # mengimpor library numpy untuk perhitungan numerik dan vektor
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat visualisasi grafik

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # membaca transaksi_bersih.csv dan mengurai kolom tanggal sebagai datetime
produk = pd.read_csv("produk.csv") # membaca tabel referensi produk dari produk.csv
toko = pd.read_csv("toko.csv") # membaca tabel referensi toko dari toko.csv
print(trx.shape, produk.shape, toko.shape) # mencetak dimensi (baris, kolom) ketiga tabel
print(produk.head(3)) # mencetak 3 baris pertama tabel produk untuk melihat isinya
