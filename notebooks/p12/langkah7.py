import pandas as pd # mengimpor library pandas untuk mengolah data dashboard
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk menyusun tata letak dashboard satu halaman

d = pd.read_excel("latihan_dashboard.xlsx") # memuat data dari latihan_dashboard.xlsx dari langkah 4
bulanan = d.groupby("bulan")["total"].sum() / 1e6 # menghitung pendapatan bulanan dalam juta Rp dari langkah 6

kpi = [("Total pendapatan", f"Rp{d['total'].sum() / 1e6:,.1f} jt"), ("Transaksi", f"{len(d):,}"), # menyusun daftar tuple kartu KPI baris atas (judul, nilai terformat)
       ("Rata-rata/transaksi", f"Rp{d['total'].mean() / 1e3:,.1f} rb"), # kartu KPI ketiga untuk rata-rata nilai transaksi dalam ribuan
       ("Kota terbaik", d.groupby("kota")["total"].sum().idxmax())] # kartu KPI keempat untuk nama kota dengan total pendapatan tertinggi
fig = plt.figure(figsize=(9, 5)) # membuat kanvas dashboard berukuran 9 x 5 inci
for i, (lab, val) in enumerate(kpi): # perulangan untuk menggambar 4 kartu KPI pada baris atas
    ax = fig.add_axes([0.03 + i * 0.245, 0.74, 0.22, 0.2]) # menempatkan kotak axes kartu KPI ke-i secara horizontal
    ax.axis("off") # menyembunyikan garis sumbu dan angka pada kartu KPI
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, color="#DCE8F5", transform=ax.transAxes)) # menggambar latar belakang persegi panjang biru muda pada kartu KPI
    ax.text(0.06, 0.62, lab, fontsize=9, color="#404040", transform=ax.transAxes) # menuliskan teks label KPI di bagian atas kartu
    ax.text(0.06, 0.2, val, fontsize=15, weight="bold", color="#1F4E79", transform=ax.transAxes) # menuliskan nilai utama KPI dengan huruf tebal dan besar
ax1 = fig.add_axes([0.06, 0.1, 0.42, 0.5]) # menambahkan area grafik kiri bawah untuk tren bulanan
ax1.plot(bulanan.index.str[5:], bulanan.values, marker="o", color="#548235") # menggambar grafik garis tren menggunakan angka bulan (MM)
ax1.set_title("Pendapatan bulanan (juta Rp)", fontsize=10) # memberi judul grafik tren bulanan
ax2 = fig.add_axes([0.62, 0.1, 0.35, 0.5]) # menambahkan area grafik kanan bawah untuk pendapatan per kategori
kat = (d.groupby("kategori")["total"].sum() / 1e6).sort_values() # menghitung dan mengurutkan pendapatan per kategori dalam juta rupiah
ax2.barh(kat.index, kat.values, color="#2E75B6") # menggambar grafik batang horizontal pendapatan per kategori
ax2.set_title("Pendapatan per kategori (juta Rp)", fontsize=10) # memberi judul grafik batang kategori
plt.show() # menampilkan seluruh dashboard satu halaman ke layar
