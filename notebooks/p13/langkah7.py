kerangka_cerita = [ # daftar tuple berisi kerangka cerita data (Bagian, Isi)
    ("Konteks", "Minang Mart memiliki 3 toko dan ingin meningkatkan laba tahun 2026."), # latar belakang bisnis yang menjadi tujuan analisis
    ("Temuan 1", "Hari dengan pendapatan rata-rata tertinggi (langkah 2 dan 6)."), # temuan pertama mengenai pola waktu belanja pelanggan
    ("Temuan 2", "Kategori dengan laba terbesar dan margin tertinggi (langkah 3)."), # temuan kedua mengenai profitabilitas tiap kategori produk
    ("Temuan 3", "Hubungan diskon dengan jumlah pembelian (langkah 4)."), # temuan ketiga mengenai efektivitas program diskon
    ("Rekomendasi", "Contoh: tambah kasir pada hari tersibuk; perbanyak promosi kategori margin tinggi; evaluasi program diskon."), # usulan tindakan bisnis berdasarkan temuan
] # penutup kerangka cerita

print("Kerangka Cerita Data Langkah 7 (Konteks - Temuan - Rekomendasi):") # mencetak judul kerangka cerita data
for bagian, isi in kerangka_cerita: # perulangan untuk menampilkan tiap bagian dan isinya
    print(f"- {bagian:<11}: {isi}") # mencetak nama bagian cerita data diikuti penjelasan isinya
