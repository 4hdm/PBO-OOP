class Kendaraan:
    # a. Class attribute: bahan_bakar
    bahan_bakar = "Bensin/Diesel"

    # b. Constructor untuk inisialisasi instance attributes
    def __init__(self, merk, warna, tahun):
        # Instance attributes
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    # Method untuk menampilkan detail kendaraan
    def info_kendaraan(self):
        return (f"Merk: {self.merk}, Warna: {self.warna}, Tahun: {self.tahun}")

# 1. Membuat objek (Instansiasi)
mobil1 = Kendaraan("Toyota", "Merah", 2020)
mobil2 = Kendaraan("Honda", "Hitam", 2023)

# 2. c. Demonstrasi Perbedaan Akses
print("--- Akses Atribut Instans (Unik per Objek) ---")
# Akses instance attribute (merk, warna, tahun) menggunakan objek
print(f"Detail Mobil 1: {mobil1.info_kendaraan()}")
print(f"Detail Mobil 2: {mobil2.info_kendaraan()}")

print("\n--- Akses Atribut Kelas (Sama untuk Semua Objek) ---")
# Akses Class Attribute menggunakan Nama Class
print(f"Bahan Bakar (Via Class): {Kendaraan.bahan_bakar}")
# Akses Class Attribute menggunakan Objek (disarankan menggunakan Nama Class)
print(f"Bahan Bakar Mobil 1 (Via Object): {mobil1.bahan_bakar}")
print(f"Bahan Bakar Mobil 2 (Via Object): {mobil2.bahan_bakar}")

# Contoh Perubahan Class Attribute
Kendaraan.bahan_bakar = "Bensin/Listrik"
print(f"\n[Setelah diubah] Bahan Bakar (Via Class): {Kendaraan.bahan_bakar}")
print(f"[Setelah diubah] Bahan Bakar Mobil 2 (Via Object): {mobil2.bahan_bakar}")