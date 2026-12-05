rumus_kpi = [ # daftar tuple berisi sel, label KPI, dan rumus Excel pada sheet Dashboard
    ("B2", "Total pendapatan", "=SUM(tblData[total])"), # rumus menjumlahkan seluruh kolom total pada tblData
    ("B3", "Jumlah transaksi", "=COUNTA(tblData[id_transaksi])"), # rumus menghitung jumlah baris transaksi pada tblData
    ("B4", "Rata-rata per transaksi", "=B2/B3"), # rumus membagi total pendapatan (B2) dengan jumlah transaksi (B3)
    ("B5", "Pendapatan Padang", '=SUMIFS(tblData[total],tblData[kota],"Padang")'), # rumus menjumlahkan total khusus kota Padang
    ("B6", "Transaksi QRIS", '=COUNTIFS(tblData[metode_bayar],"QRIS")'), # rumus menghitung banyaknya transaksi dengan metode bayar QRIS
] # penutup daftar rumus KPI

print("Rumus Excel Langkah 3 (Sheet Dashboard):") # mencetak judul daftar rumus Excel
for sel, label, rumus in rumus_kpi: # perulangan untuk membaca setiap sel, label, dan rumus
    print(f"{sel} | {label:<24} | {rumus}") # mencetak detail sel, nama KPI, dan rumus Excel-nya
