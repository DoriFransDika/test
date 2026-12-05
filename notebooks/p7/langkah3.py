import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi dari langkah 1

print("Baris duplikat:", df.duplicated().sum()) # menghitung dan mencetak jumlah baris yang sama persis di seluruh kolom
