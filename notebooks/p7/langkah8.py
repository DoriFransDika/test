import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1

bersih = df.drop_duplicates().copy() # menghapus baris duplikat dan menyalinnya ke DataFrame baru bernama bersih
print("Sebelum:", len(df), "baris | Sesudah:", len(bersih), "baris") # membandingkan jumlah baris sebelum dan sesudah duplikat dihapus
