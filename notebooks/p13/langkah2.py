import pandas as pd # mengimpor library pandas untuk mengolah dan mengelompokkan data harian

trx = pd.read_csv("transaksi_bersih.csv", parse_dates=["tanggal"]) # memuat data transaksi bersih dari langkah 1
produk = pd.read_csv("produk.csv") # memuat tabel produk dari langkah 1
toko = pd.read_csv("toko.csv") # memuat tabel toko dari langkah 1
data = trx.merge(produk, on="id_produk").merge(toko[["id_toko", "kota"]], on="id_toko") # menggabungkan tabel dari langkah 1
data["hari"] = data["tanggal"].dt.dayofweek  # 0 = Senin (mengambil indeks hari dari langkah 1)

nama_hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"] # daftar singkatan nama hari dari Senin hingga Minggu
harian = data.groupby([data["tanggal"].dt.date, "hari"])["total"].sum().reset_index() # menjumlahkan total pendapatan per tanggal unik beserta kode harinya
rata_hari = harian.groupby("hari")["total"].mean() / 1e3 # menghitung rata-rata pendapatan harian per hari dalam seminggu dalam satuan ribu Rp
rata_hari.index = nama_hari # mengganti indeks angka 0-6 menjadi singkatan nama hari
print(rata_hari.round(0)) # mencetak rata-rata pendapatan per hari dibulatkan tanpa desimal
