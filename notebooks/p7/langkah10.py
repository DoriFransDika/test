import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1
bersih = df.drop_duplicates().copy() # menghapus baris duplikat dari langkah 8

awal = len(bersih) # menyimpan jumlah baris sebelum penyaringan kolom qty
bersih = bersih.dropna(subset=["qty"]) # menghapus baris yang memiliki nilai qty kosong (NaN)
bersih = bersih[(bersih["qty"] > 0) & (bersih["qty"] <= 100)].copy() # menyaring agar hanya menyimpan qty lebih dari 0 dan maksimal 100
bersih["qty"] = bersih["qty"].astype(int) # mengubah tipe data kolom qty dari float menjadi integer
print("Baris dikeluarkan:", awal - len(bersih)) # mencetak jumlah baris bermasalah yang berhasil dibuang
print("Sisa baris :", len(bersih)) # mencetak jumlah sisa baris data yang valid
