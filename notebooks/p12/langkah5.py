import pandas as pd # mengimpor library pandas untuk membaca file Excel dan membuat pivot table

d = pd.read_excel("latihan_dashboard.xlsx") # memuat data dari latihan_dashboard.xlsx dari langkah 4

pv = d.pivot_table(index="kategori", columns="kota", values="total", aggfunc="sum", margins=True, margins_name="Total") # membuat tabel pivot jumlah total pendapatan per kategori dan kota beserta total margin
print((pv / 1e6).round(1)) # mencetak tabel pivot dalam satuan juta rupiah dibulatkan 1 desimal
