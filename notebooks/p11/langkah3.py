import sqlite3 # mengimpor modul sqlite3 untuk terhubung ke database minangmart.db
import pandas as pd # mengimpor library pandas untuk menjalankan query SQL

con = sqlite3.connect("minangmart.db") # membuka koneksi ke database minangmart.db dari langkah 1
def q(sql): # mendefinisikan fungsi pembantu q dari langkah 1
    return pd.read_sql(sql, con) # menjalankan query SQL dan mengembalikan hasilnya sebagai DataFrame

print(q("""
SELECT id_transaksi, tanggal, metode_bayar, total
FROM transaksi
WHERE metode_bayar = 'QRIS'
ORDER BY total DESC
LIMIT 5
""")) # menyaring transaksi metode QRIS, mengurutkan dari total terbesar ke terkecil, lalu mengambil 5 teratas
