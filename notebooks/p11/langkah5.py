import sqlite3 # mengimpor modul sqlite3 untuk terhubung ke database minangmart.db
import pandas as pd # mengimpor library pandas untuk menjalankan query SQL

con = sqlite3.connect("minangmart.db") # membuka koneksi ke database minangmart.db dari langkah 1
def q(sql): # mendefinisikan fungsi pembantu q dari langkah 1
    return pd.read_sql(sql, con) # menjalankan query SQL dan mengembalikan hasilnya sebagai DataFrame

print(q("""
SELECT p.kategori,
       COUNT(*) AS transaksi,
       ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta
FROM transaksi t
JOIN produk p ON t.id_produk = p.id_produk
GROUP BY p.kategori
HAVING SUM(t.total) > 40000000
ORDER BY pendapatan_juta DESC
""")) # menggabungkan tabel transaksi dan produk, mengelompokkan per kategori, menyaring pendapatan > 40 juta dengan HAVING
