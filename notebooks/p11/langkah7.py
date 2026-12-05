import sqlite3 # mengimpor modul sqlite3 untuk terhubung ke database minangmart.db
import pandas as pd # mengimpor library pandas untuk menjalankan query SQL
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk memvisualisasikan hasil query SQL

con = sqlite3.connect("minangmart.db") # membuka koneksi ke database minangmart.db dari langkah 1
def q(sql): # mendefinisikan fungsi pembantu q dari langkah 1
    return pd.read_sql(sql, con) # menjalankan query SQL dan mengembalikan hasilnya sebagai DataFrame

hasil = q("""
SELECT k.kota, ROUND(SUM(t.total) / 1e6, 1) AS pendapatan_juta
FROM transaksi t JOIN toko k ON t.id_toko = k.id_toko
GROUP BY k.kota ORDER BY pendapatan_juta DESC
""") # mengambil total pendapatan per kota toko dalam juta Rp dan menyimpannya ke DataFrame hasil
print(hasil) # mencetak tabel hasil query pendapatan per kota
plt.figure(figsize=(6.5, 3.2)) # membuat kanvas grafik berukuran 6.5 x 3.2 inci
plt.bar(hasil["kota"], hasil["pendapatan_juta"], color="#1F4E79") # menggambar grafik batang pendapatan per kota
plt.title("Pendapatan 2025 per kota toko (juta Rp)") # memberi judul grafik batang
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik batang ke layar
con.close() # menutup koneksi database SQLite setelah semua proses selesai
