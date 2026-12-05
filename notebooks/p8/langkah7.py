import pandas as pd # mengimpor library pandas untuk membaca dan menganalisis file CSV

dp = pd.read_csv("data_penjualan.csv") # membaca dataset penjualan elektronik dari file data_penjualan.csv
dp["Pendapatan"] = dp["Harga"] * dp["Terjual"] # menambahkan kolom Pendapatan hasil perkalian Harga dan unit Terjual
print(dp[["Harga", "Terjual", "Pendapatan"]].describe().round(0)) # mencetak ringkasan statistik deskriptif tiga kolom utama dibulatkan tanpa desimal
print("Unit terbanyak :", dp.loc[dp["Terjual"].idxmax(), "Produk"]) # mencari dan mencetak nama produk dengan jumlah unit terjual terbanyak
print("Pendapatan terbesar:", dp.loc[dp["Pendapatan"].idxmax(), "Produk"]) # mencari dan mencetak nama produk dengan pendapatan terbesar
