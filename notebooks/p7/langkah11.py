import pandas as pd # mengimpor library pandas untuk memuat dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1
bersih = df.drop_duplicates().copy() # menghapus baris duplikat dari langkah 8
bersih = bersih.dropna(subset=["qty"]) # menghapus baris qty kosong dari langkah 10
bersih = bersih[(bersih["qty"] > 0) & (bersih["qty"] <= 100)].copy() # menyaring nilai qty wajar dari langkah 10

bersih["tanggal"] = pd.to_datetime(bersih["tanggal"], format="mixed", dayfirst=True) # mengonversi kolom tanggal ke tipe datetime dengan mendukung format campuran
print(bersih["tanggal"].min().date(), "s.d.", bersih["tanggal"].max().date()) # mencetak rentang tanggal paling awal hingga paling akhir
print("Jumlah bulan:", bersih["tanggal"].dt.month.nunique()) # menghitung dan mencetak jumlah bulan unik dalam data
