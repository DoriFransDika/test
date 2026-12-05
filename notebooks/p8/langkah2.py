import pandas as pd # mengimpor library pandas untuk membaca file CSV

gaji = pd.read_csv("gaji_karyawan.csv") # memuat dataset gaji karyawan dari langkah 1

g = gaji["gaji_juta"] # menyimpan kolom gaji_juta ke variabel Series g agar penulisan lebih ringkas
print("Mean :", round(g.mean(), 2)) # menghitung dan mencetak rata-rata (mean) gaji dibulatkan 2 desimal
print("Median:", g.median()) # menghitung dan mencetak nilai tengah (median) gaji
print("Modus :", g.mode().tolist()) # mencari dan mencetak nilai yang paling sering muncul (modus) sebagai list
