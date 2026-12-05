import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi dari langkah 1

bukan_iso = ~df["tanggal"].str.match(r"^\d{4}-\d{2}-\d{2}$") # menandai baris yang format tanggalnya tidak sesuai pola YYYY-MM-DD
print("Tanggal format lain:", bukan_iso.sum()) # mencetak jumlah baris yang memiliki format tanggal selain YYYY-MM-DD
print(df.loc[bukan_iso, "tanggal"].head(3).tolist()) # menampilkan 3 contoh pertama nilai tanggal yang formatnya berbeda
