class Dosen:
    def __init__(self, nama, matkul, nidn):
        self.nama = nama
        self.matkul = matkul
        self.nidn = nidn

    def perkenalan(self):
        return f"Halo, saya {self.nama} Mengajar matakuliah {self.matkul} dengan Nidn {self.nidn}"

# Pembuatan object
dsn1 = Dosen("ir.abadi nugroho, M.kom","Pemrograman berorientasi objek", "1104129002")
dsn2 = Dosen("rianindya chandra hardika, M.eng","pemikiran desain", "6861772673130322")

print(dsn1.perkenalan())
print(dsn2.perkenalan())
