import pandas as pd # mengimpor library pandas untuk memuat dan menyimpan dataset

df = pd.read_csv("transaksi_minangmart_2025.csv") # memuat dataset transaksi mentah dari langkah 1
df["total"] = df["qty"] * df["harga_satuan"] * (1 - df["diskon_pct"] / 100) # menghitung total kotor per baris dari langkah 7
total_kotor = df["total"].sum() # menghitung total penjualan kotor dari langkah 7
bersih = df.drop_duplicates().copy() # menghapus baris duplikat dari langkah 8
peta = {"qris": "QRIS", "tunai": "Tunai", "debit": "Debit"} # kamus pemetaan metode bayar dari langkah 9
bersih["metode_bayar"] = bersih["metode_bayar"].str.strip().str.lower().map(peta) # menyeragamkan metode bayar dari langkah 9
bersih = bersih.dropna(subset=["qty"]) # menghapus qty kosong dari langkah 10
bersih = bersih[(bersih["qty"] > 0) & (bersih["qty"] <= 100)].copy() # menyaring qty wajar dari langkah 10
bersih["qty"] = bersih["qty"].astype(int) # mengubah tipe qty menjadi integer dari langkah 10
bersih["tanggal"] = pd.to_datetime(bersih["tanggal"], format="mixed", dayfirst=True) # menyeragamkan format tanggal dari langkah 11

bersih["total"] = bersih["qty"] * bersih["harga_satuan"] * (1 - bersih["diskon_pct"] / 100) # menghitung ulang kolom total menggunakan data yang sudah bersih
total_bersih = bersih["total"].sum() # menjumlahkan total penjualan setelah data dibersihkan
print(f"Total data kotor : Rp{total_kotor:,.0f}") # mencetak total penjualan data kotor sebagai pembanding
print(f"Total data bersih: Rp{total_bersih:,.0f}") # mencetak total penjualan data bersih
print(f"Selisih : Rp{total_bersih - total_kotor:,.0f}") # mencetak selisih antara total data bersih dan total data kotor
bersih.to_csv("transaksi_bersih.csv", index=False) # menyimpan DataFrame bersih ke file transaksi_bersih.csv tanpa kolom indeks
print("Data bersih disimpan:", bersih.shape) # mencetak konfirmasi penyimpanan beserta ukuran (baris, kolom) data bersih
