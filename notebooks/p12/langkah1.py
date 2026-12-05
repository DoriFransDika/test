import pandas as pd # mengimpor library pandas untuk menggabungkan data dan mengekspornya ke Excel

trx = pd.read_csv("transaksi_bersih.csv") # membaca file CSV transaksi bersih
produk = pd.read_csv("produk.csv") # membaca file CSV referensi produk
toko = pd.read_csv("toko.csv") # membaca file CSV referensi toko
data = (trx.merge(produk[["id_produk", "nama_produk", "kategori"]], on="id_produk") # menggabungkan transaksi dengan kolom nama_produk dan kategori dari produk
           .merge(toko[["id_toko", "kota"]], on="id_toko")) # menggabungkan hasilnya dengan kolom kota dari tabel toko
data["bulan"] = data["tanggal"].str[:7] # mengambil 7 karakter pertama tanggal (YYYY-MM) sebagai kolom bulan
kolom = ["id_transaksi", "tanggal", "bulan", "kota", "nama_produk", "kategori", "qty", "harga_satuan", "diskon_pct", "metode_bayar", "total"] # menentukan urutan kolom untuk file Excel latihan
data[kolom].to_excel("latihan_dashboard.xlsx", sheet_name="Data", index=False) # menyimpan tabel gabungan ke file Excel latihan_dashboard.xlsx di sheet Data
print("Baris data:", len(data)) # mencetak jumlah baris data yang diekspor ke Excel
