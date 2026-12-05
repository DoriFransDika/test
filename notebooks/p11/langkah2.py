import sqlite3 # mengimpor modul sqlite3 untuk terhubung ke database minangmart.db
import pandas as pd # mengimpor library pandas untuk menjalankan query SQL

con = sqlite3.connect("minangmart.db") # membuka koneksi ke database minangmart.db dari langkah 1
def q(sql): # mendefinisikan fungsi pembantu q dari langkah 1
    return pd.read_sql(sql, con) # menjalankan query SQL dan mengembalikan hasilnya sebagai DataFrame

print(q("""
SELECT id_transaksi, tanggal, id_produk, qty, total
FROM transaksi
LIMIT 5
""")) # memilih 5 kolom dari tabel transaksi dan membatasi tampilan hanya 5 baris pertama
