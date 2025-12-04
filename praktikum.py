class DaftarNilai:
    def __init__(self):
        self.data = {}  # menyimpan data dalam bentuk dictionary {nama: nilai}

    def tambah(self):
        print("\n=== Tambah Data Mahasiswa ===")
        nama = input("Masukkan nama mahasiswa: ")
        nilai = float(input("Masukkan nilai mahasiswa: "))
        self.data[nama] = nilai
        print(f"Data {nama} berhasil ditambahkan!\n")

    def tampilkan(self):
        print("\n=== Daftar Nilai Mahasiswa ===")
        if not self.data:
            print("Belum ada data.")
        else:
            for nama, nilai in self.data.items():
                print(f"Nama: {nama} | Nilai: {nilai}")
        print()

    def hapus(self, nama):
        print("\n=== Hapus Data Mahasiswa ===")
        if nama in self.data:
            del self.data[nama]
            print(f"Data {nama} berhasil dihapus!\n")
        else:
            print("Data tidak ditemukan!\n")

    def ubah(self, nama):
        print("\n=== Ubah Data Mahasiswa ===")
        if nama in self.data:
            nilai_baru = float(input("Masukkan nilai baru: "))
            self.data[nama] = nilai_baru
            print(f"Data {nama} berhasil diubah!\n")
        else:
            print("Data tidak ditemukan!\n")


# ===========================
# Program Utama
# ===========================

daftar = DaftarNilai()

while True:
    print("=== MENU ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Ubah Data")
    print("5. Keluar")

    pilihan = input("Pilih menu (1/2/3/4/5): ")

    if pilihan == "1":
        daftar.tambah()
    elif pilihan == "2":
        daftar.tampilkan()
    elif pilihan == "3":
        nama = input("Masukkan nama yang ingin dihapus: ")
        daftar.hapus(nama)
    elif pilihan == "4":
        nama = input("Masukkan nama yang ingin diubah: ")
        daftar.ubah(nama)
    elif pilihan == "5":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!\n")
