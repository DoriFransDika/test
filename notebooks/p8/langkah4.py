import pandas as pd # mengimpor library pandas untuk membaca file CSV

gaji = pd.read_csv("gaji_karyawan.csv") # memuat dataset gaji karyawan dari langkah 1
g = gaji["gaji_juta"] # mengambil kolom gaji_juta dari langkah 2
q1, q3 = g.quantile([0.25, 0.75]) # menghitung Q1 dan Q3 dari langkah 3

iqr = q3 - q1 # menghitung nilai IQR sebagai selisih Q3 dan Q1
bawah, atas = q1 - 1.5 * iqr, q3 + 1.5 * iqr # menentukan batas bawah dan batas atas deteksi outlier dengan metode 1.5 * IQR
print(f"Batas bawah {bawah:.2f}, batas atas {atas:.2f}") # mencetak nilai batas bawah dan batas atas outlier dengan 2 angka desimal
print(gaji[(g < bawah) | (g > atas)]) # menyaring dan mencetak baris karyawan yang gajinya di luar batas normal (outlier)
