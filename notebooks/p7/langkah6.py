import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi dari langkah 1

print(df["metode_bayar"].value_counts()) # menghitung frekuensi kemunculan tiap variasi penulisan di kolom metode_bayar
