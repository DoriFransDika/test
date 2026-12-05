import sqlite3
import pandas as pd

# 1. Membuat koneksi SQLite dan memuat tiga file CSV ke tabel database
con = sqlite3.connect("minangmart.db")
pd.read_csv("transaksi_bersih.csv").to_sql("transaksi", con, if_exists="replace", index=False)
pd.read_csv("produk.csv").to_sql("produk", con, if_exists="replace", index=False)
pd.read_csv("toko.csv").to_sql("toko", con, if_exists="replace", index=False)

def q(sql):
    return pd.read_sql(sql, con)

# 2. Query SQL: 3 produk terlaris berdasarkan SUM(qty) di setiap kota toko
hasil = q("""
WITH rekap AS (
    SELECT k.kota,
           p.nama_produk,
           SUM(t.qty) AS total_qty,
           ROW_NUMBER() OVER (
               PARTITION BY k.kota
               ORDER BY SUM(t.qty) DESC
           ) AS peringkat
    FROM transaksi t
    JOIN produk p ON t.id_produk = p.id_produk
    JOIN toko k ON t.id_toko = k.id_toko
    GROUP BY k.kota, p.nama_produk
)
SELECT kota, nama_produk, total_qty
FROM rekap
WHERE peringkat <= 3
ORDER BY kota, peringkat
""")

# 3. Mencetak hasil dan menutup koneksi database
print(hasil.to_string(index=False))
con.close()
