import pandas as pd # mengimpor library pandas untuk memuat dan memeriksa dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # membaca file CSV transaksi kotor ke dalam DataFrame df
print("Ukuran:", df.shape) # mencetak jumlah baris dan kolom dataset (baris, kolom)
print(df.head()) # mencetak 5 baris pertama dataset untuk mengenali struktur kolomnya
