import pandas as pd # mengimpor library pandas untuk membaca file CSV
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik boxplot

gaji = pd.read_csv("gaji_karyawan.csv") # memuat dataset gaji karyawan dari langkah 1
g = gaji["gaji_juta"] # mengambil kolom gaji_juta dari langkah 2

plt.figure(figsize=(7, 2.8)) # membuat kanvas grafik berukuran 7 x 2.8 inci
plt.boxplot(g, orientation="horizontal", widths=0.5) # menggambar boxplot horizontal dengan lebar kotak 0.5 untuk menampilkan sebaran dan outlier
plt.title("Satu gaji ekstrem menarik rata-rata ke atas") # memberi judul grafik yang menjelaskan temuan utama
plt.xlabel("Gaji (juta Rp)") # memberi label sumbu X dalam satuan juta rupiah
plt.yticks([]) # menyembunyikan tanda angka pada sumbu Y karena hanya ada satu boxplot
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik boxplot ke layar
