import pandas as pd # mengimpor library pandas untuk membaca file Excel latihan_dashboard.xlsx

d = pd.read_excel("latihan_dashboard.xlsx") # membaca data dari file Excel latihan_dashboard.xlsx ke DataFrame d
print(f"Total pendapatan : {d['total'].sum():,.0f}") # mencetak total keseluruhan pendapatan untuk mencocokkan rumus SUM Excel
print(f"Jumlah transaksi : {len(d):,}") # mencetak jumlah seluruh baris transaksi untuk mencocokkan rumus COUNTA Excel
print(f"Rata-rata per transaksi: {d['total'].mean():,.0f}") # mencetak rata-rata nilai per transaksi untuk mencocokkan B2/B3
print(f"Pendapatan Padang : {d.loc[d['kota'] == 'Padang', 'total'].sum():,.0f}") # mencetak total pendapatan khusus kota Padang untuk mencocokkan SUMIFS
print(f"Transaksi QRIS : {(d['metode_bayar'] == 'QRIS').sum():,}") # mencetak jumlah transaksi metode QRIS untuk mencocokkan COUNTIFS
