import pandas as pd # mengimpor library pandas untuk membaca Excel dan mengelompokkan data bulanan
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk menggambar grafik tren garis

d = pd.read_excel("latihan_dashboard.xlsx") # memuat data dari latihan_dashboard.xlsx dari langkah 4

bulanan = d.groupby("bulan")["total"].sum() / 1e6 # menghitung total pendapatan per bulan lalu mengubah satuannya menjadi juta rupiah
plt.figure(figsize=(7.5, 3.3)) # membuat kanvas grafik berukuran 7.5 x 3.3 inci
plt.plot(bulanan.index, bulanan.values, marker="o", color="#548235") # menggambar grafik garis tren bulanan dengan penanda titik dan warna hijau
plt.title("Tren pendapatan bulanan Minang Mart 2025 (juta Rp)") # memberi judul grafik tren
plt.xticks(rotation=45) # memutar label bulan di sumbu X sebesar 45 derajat agar mudah dibaca
plt.grid(alpha=0.3) # menampilkan garis kisi tipis dengan transparansi 0.3
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan jendela grafik ke layar
