import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi dari langkah 1

print(df.isna().sum()) # menghitung dan mencetak jumlah nilai kosong (NaN) di setiap kolom
