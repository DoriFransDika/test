import pandas as pd # mengimpor library pandas untuk membaca file CSV

gaji = pd.read_csv("gaji_karyawan.csv") # memuat dataset gaji karyawan dari langkah 1
g = gaji["gaji_juta"] # mengambil kolom gaji_juta dari langkah 2
q1, q3 = g.quantile([0.25, 0.75]) # menghitung Q1 dan Q3 dari langkah 3
iqr = q3 - q1 # menghitung IQR dari langkah 4
atas = q3 + 1.5 * iqr # menghitung batas atas outlier dari langkah 4

tanpa = g[g <= atas] # menyaring data gaji agar hanya menyertakan nilai yang tidak melebihi batas atas (tanpa outlier)
print(f"Dengan outlier : mean {g.mean():.2f}, median {g.median():.2f}") # mencetak perbandingan mean dan median saat outlier masih ada
print(f"Tanpa outlier : mean {tanpa.mean():.2f}, median {tanpa.median():.2f}") # mencetak perbandingan mean dan median setelah outlier dibuang
