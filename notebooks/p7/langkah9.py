import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1
bersih = df.drop_duplicates().copy() # menghapus baris duplikat dari langkah 8

peta = {"qris": "QRIS", "tunai": "Tunai", "debit": "Debit"} # membuat kamus pemetaan huruf kecil ke penulisan standar yang benar
bersih["metode_bayar"] = bersih["metode_bayar"].str.strip().str.lower().map(peta) # menghapus spasi, ubah ke huruf kecil, lalu petakan ke penulisan baku
print(bersih["metode_bayar"].value_counts()) # mencetak jumlah transaksi per metode bayar setelah diseragamkan
