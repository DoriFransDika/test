import pandas as pd # mengimpor library pandas untuk membaca file CSV
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk visualisasi data

gaji = pd.read_csv("gaji_karyawan.csv") # membaca dataset gaji karyawan dari file gaji_karyawan.csv
print(gaji["gaji_juta"].tolist()) # mengonversi kolom gaji_juta menjadi list Python lalu mencetaknya
