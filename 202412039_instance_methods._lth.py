class ManajerInventori:
    """
    Kelas untuk mengelola inventori barang dengan fungsionalitas tambah,
    hapus, dan lihat inventori.
    """
    def __init__(self):
        # Inventori disimpan dalam dictionary: {nama_barang: stok}
        self.inventori = {}

    # a & b. Method untuk menambah barang dan stok
    def tambah_barang(self, nama_barang, stok=1):
        """Menambahkan stok barang baru atau menambah stok barang yang sudah ada."""
        if nama_barang in self.inventori:
            self.inventori[nama_barang] += stok
            print(f" Stok '{nama_barang}' berhasil ditambahkan sebanyak {stok}. Total stok: {self.inventori[nama_barang]}")
        else:
            self.inventori[nama_barang] = stok
            print(f" Barang baru '{nama_barang}' berhasil ditambahkan dengan stok awal {stok}.")

    # a & b. Method untuk menghapus/mengurangi stok barang
    def hapus_barang(self, nama_barang, jumlah_hapus):
        """Mengurangi stok barang atau menghapus barang jika stok mencapai nol."""
        if nama_barang not in self.inventori:
            print(f" Error: Barang '{nama_barang}' tidak ditemukan dalam inventori.")
            return

        stok_saat_ini = self.inventori[nama_barang]

        if jumlah_hapus >= stok_saat_ini:
            del self.inventori[nama_barang]
            print(f" Barang '{nama_barang}' (stok {stok_saat_ini}) dihapus sepenuhnya dari inventori.")
        elif jumlah_hapus > 0:
            self.inventori[nama_barang] -= jumlah_hapus
            print(f" Stok '{nama_barang}' berhasil dikurangi {jumlah_hapus}. Sisa stok: {self.inventori[nama_barang]}")
        else:
            print(" Jumlah hapus harus positif.")

    # a. Method untuk melihat inventori
    def lihat_inventori(self):
        """Menampilkan daftar lengkap inventori saat ini."""
        print("\n=== Laporan Inventori Saat Ini ===")
        if not self.inventori:
            print("Inventori kosong.")
            return

        for nama, stok in self.inventori.items():
            print(f"- {nama}: {stok} unit")
        print("================================")

# c. Demonstrasi semua method yang telah dibuat
print("--- DEMONSTRASI MANAJER INVENTORI ---")
manajer = ManajerInventori()

# 1. Menambah Barang
manajer.tambah_barang("Laptop Acer", 15)
manajer.tambah_barang("Monitor LG", 8)
manajer.tambah_barang("Keyboard Mekanik", 20)

# 2. Menambah Stok Barang yang Sudah Ada
manajer.tambah_barang("Laptop Acer", 5)

# 3. Melihat Inventori Awal
manajer.lihat_inventori()

# 4. Mengurangi Stok
manajer.hapus_barang("Monitor LG", 3)
manajer.hapus_barang("Keyboard Mekanik", 5)

# 5. Menghapus Barang Sampai Stok Nol
manajer.hapus_barang("Laptop Acer", 30) # Stok 20, akan dihapus total

# 6. Mencoba menghapus barang yang tidak ada
manajer.hapus_barang("Mouse Logitech", 1)

# 7. Melihat Inventori Akhir
manajer.lihat_inventori()