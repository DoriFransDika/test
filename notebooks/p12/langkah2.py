instruksi = [ # daftar langkah kerja di Microsoft Excel untuk memformat data sebagai Table
    "1. Buka latihan_dashboard.xlsx.", # langkah pertama membuka file Excel hasil langkah 1
    "2. Klik salah satu sel data -> Insert -> Table (Ctrl+T) -> centang My table has headers -> OK.", # langkah mengubah rentang data menjadi objek Table Excel
    "3. Ganti nama tabel menjadi tblData di tab Table Design.", # langkah memberi nama tabel tblData agar mudah dipakai pada rumus
] # penutup daftar instruksi

print("Panduan Excel Langkah 2 (Format sebagai tabel):") # mencetak judul panduan langkah 2
for item in instruksi: # perulangan untuk menampilkan tiap poin instruksi
    print(item) # mencetak satu baris instruksi Excel
