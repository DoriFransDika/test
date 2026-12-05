import pandas as pd

# 1. Membaca file transaksi_bersih.csv
trx = pd.read_csv("transaksi_bersih.csv")
h = trx["harga_satuan"]

# 2. Statistik deskriptif kolom harga_satuan (mengikuti Langkah 2, 3, dan 7)
print("=== RINGKASAN DESCRIBE ===")
print(h.describe().round(2))

print("\n=== UKURAN PEMUSATAN ===")
print("Mean  :", round(h.mean(), 2))
print("Median:", h.median())
print("Modus :", h.mode().tolist())

print("\n=== UKURAN PENYEBARAN ===")
print("Min - Max   :", h.min(), "-", h.max())
print("Rentang     :", h.max() - h.min())
print("Std (sampel):", round(h.std(), 2))
q1, q3 = h.quantile([0.25, 0.75])
print("Q1, Q3      :", q1, q3)
iqr = q3 - q1
print("IQR         :", round(iqr, 2))

# 3. Deteksi outlier dengan metode IQR (mengikuti Langkah 4)
bawah, atas = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outlier = trx[(h < bawah) | (h > atas)]

print("\n=== DETEKSI OUTLIER (IQR) ===")
print(f"Batas bawah: {bawah:.2f}, Batas atas: {atas:.2f}")
print("Jumlah baris outlier:", len(outlier))
print("Nilai harga_satuan outlier:", sorted(outlier["harga_satuan"].unique().tolist()))
print(outlier.head(10))
