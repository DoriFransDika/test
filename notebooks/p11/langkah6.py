import sqlite3 # mengimpor modul sqlite3 untuk terhubung ke database minangmart.db
import pandas as pd # mengimpor library pandas untuk menjalankan query SQL

con = sqlite3.connect("minangmart.db") # membuka koneksi ke database minangmart.db dari langkah 1
def q(sql): # mendefinisikan fungsi pembantu q dari langkah 1
    return pd.read_sql(sql, con) # menjalankan query SQL dan mengembalikan hasilnya sebagai DataFrame

print(q("""
SELECT substr(t.tanggal, 1, 7) AS bulan,
       ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta
FROM transaksi t
JOIN toko k ON t.id_toko = k.id_toko
WHERE k.kota = 'Padang'
GROUP BY bulan
ORDER BY bulan
""")) # menghitung pendapatan bulanan khusus toko kota Padang dengan mengekstrak 7 karakter pertama tanggal (YYYY-MM)
