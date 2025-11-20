class Mahasiswa:
    # 2.b. Class attribute
    universitas = "STITEK Bontang"

    # 3.a. Constructor (__init__)
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        # 2.a. Instance attributes
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # 3.b. Method perkenalan_diri
    def perkenalan_diri(self):
        print(f"Halo! Nama saya {self.nama} dengan NIM {self.nim}.")
        print(f"Saya adalah mahasiswa {self.jurusan} dari {Mahasiswa.universitas}.")

    # 3.c. Method update_ipk
    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            print(f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk:.2f}.")
        else:
            print("Pembaruan gagal: Nilai IPK tidak valid (harus antara 0.00 dan 4.00).")

    # 3.d. Method predikat_kelulusan
    def predikat_kelulusan(self):
        ipk = self.ipk
        predikat = ""
        if ipk >= 3.5:
            predikat = "Cum Laude"
        elif ipk >= 3.0:
            predikat = "Sangat Memuaskan"
        elif ipk >= 2.5:
            predikat = "Memuaskan"
        elif ipk >= 2.0:
            predikat = "Lulus"
        else:
            predikat = "Belum Memenuhi Syarat Kelulusan"

        print(f"IPK saat ini: {self.ipk:.2f}. Predikat kelulusan: **{predikat}**.")

# --- 4. Instansiasi & Demonstrasi ---

print("--- DEMONSTRASI PROGRAM MAHASISWA STITEK ---")

# 4.a. Buat 3 object mahasiswa dengan data berbeda
mhs1 = Mahasiswa("Ahmad Bachtiar", "210101001", "Teknik Informatika", 3.65)
mhs2 = Mahasiswa("Citra Dewi", "220102005", "Teknik Industri", 2.95)
mhs3 = Mahasiswa("Bima Sakti", "230101015", "Teknik Informatika") # IPK default 0.0

print("\n\n== Mahasiswa 1 (Ahmad Bachtiar) ==")
# 4.b. Demonstrasi methods
mhs1.perkenalan_diri()
mhs1.predikat_kelulusan() # IPK 3.65 -> Cum Laude

print("\n\n== Mahasiswa 2 (Citra Dewi) ==")
mhs2.perkenalan_diri()
mhs2.predikat_kelulusan() # IPK 2.95 -> Memuaskan
mhs2.update_ipk(3.10) # Update IPK
mhs2.predikat_kelulusan() # IPK 3.10 -> Sangat Memuaskan

print("\n\n== Mahasiswa 3 (Bima Sakti) ==")
mhs3.perkenalan_diri()
mhs3.predikat_kelulusan() # IPK 0.0 -> Belum Memenuhi Syarat
mhs3.update_ipk(2.78)
mhs3.predikat_kelulusan() # IPK 2.78 -> Memuaskan