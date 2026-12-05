import sqlite3 # mengimpor modul sqlite3 bawaan Python untuk mengelola database SQLite
import pandas as pd # mengimpor library pandas untuk membaca CSV dan menjalankan query SQL

con = sqlite3.connect("minangmart.db") # membuka atau membuat file database SQLite bernama minangmart.db
pd.read_csv("transaksi_bersih.csv").to_sql("transaksi", con, if_exists="replace", index=False) # menyimpan CSV transaksi bersih ke tabel transaksi
pd.read_csv("produk.csv").to_sql("produk", con, if_exists="replace", index=False) # menyimpan CSV produk ke tabel produk
pd.read_csv("toko.csv").to_sql("toko", con, if_exists="replace", index=False) # menyimpan CSV toko ke tabel toko

def q(sql): # mendefinisikan fungsi pembantu q untuk mengeksekusi query SQL dan mengembalikan DataFrame
    return pd.read_sql(sql, con) # menjalankan query SQL pada koneksi con dan mengembalikan hasilnya sebagai DataFrame

print(q("SELECT name FROM sqlite_master WHERE type='table'")) # menampilkan daftar seluruh nama tabel yang ada di database SQLite
