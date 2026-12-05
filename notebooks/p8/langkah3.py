import pandas as pd # mengimpor library pandas untuk membaca file CSV

gaji = pd.read_csv("gaji_karyawan.csv") # memuat dataset gaji karyawan dari langkah 1
g = gaji["gaji_juta"] # mengambil kolom gaji_juta dari langkah 2

print("Min - Max :", g.min(), "-", g.max()) # mencetak nilai gaji terkecil (min) hingga terbesar (max)
print("Rentang :", g.max() - g.min()) # menghitung dan mencetak rentang (selisih nilai maksimum dan minimum)
print("Std (sampel):", round(g.std(), 2)) # menghitung dan mencetak simpangan baku (standar deviasi) sampel dibulatkan 2 desimal
q1, q3 = g.quantile([0.25, 0.75]) # menghitung kuartil bawah (Q1 / 25%) dan kuartil atas (Q3 / 75%)
print("Q1, Q3 :", q1, q3) # mencetak nilai Q1 dan Q3
print("IQR :", round(q3 - q1, 2)) # menghitung dan mencetak jangkauan antarkuartil (IQR = Q3 - Q1)
