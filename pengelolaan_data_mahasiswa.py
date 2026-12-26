# ============================================================
# PROYEK 4 - PENGELOLAAN DATA MAHASISWA
# Mata Kuliah: Logika dan Algoritma
# Kapasitas maksimum: 50 mahasiswa
# Penyimpanan: list Python (tanpa database/library eksternal)
# Versi: Responsif / Rapi untuk tampilan layar HP & Desktop
# ============================================================

KAPASITAS = 50
LEBAR = 44
dataMahasiswa = []
jumlahData = 0


def garis(karakter="="):
    print(karakter * LEBAR)


def judul(teks):
    garis("=")
    print(teks.center(LEBAR))
    garis("=")


def cari_indeks(nim_dicari):
    """Mengembalikan indeks mahasiswa jika ditemukan, selain itu -1."""
    for i in range(jumlahData):
        if dataMahasiswa[i][0] == nim_dicari:
            return i
    return -1


def tambah_data():
    global jumlahData

    judul("TAMBAH DATA MAHASISWA")

    if jumlahData >= KAPASITAS:
        print("Kapasitas penuh. Maksimal 50 mahasiswa.")
        return

    nim = input("NIM           : ").strip()
    if nim == "":
        print("NIM tidak boleh kosong.")
        return

    if cari_indeks(nim) != -1:
        print("NIM telah terdaftar. Gunakan NIM lain.")
        return

    nama = input("Nama Mahasiswa: ").strip()
    prodi = input("Program Studi : ").strip()

    if nama == "" or prodi == "":
        print("Nama dan program studi tidak boleh kosong.")
        return

    try:
        semester = int(input("Semester      : "))
        if semester < 1:
            print("Semester harus angka minimal 1.")
            return
    except ValueError:
        print("Semester harus diisi dengan angka.")
        return

    dataMahasiswa.append([nim, nama, prodi, semester])
    jumlahData += 1
    print("Data mahasiswa berhasil ditambahkan.")


def tampilkan_data():
    judul("DAFTAR DATA MAHASISWA")

    if jumlahData == 0:
        print("Belum ada data mahasiswa.")
        return

    for i in range(jumlahData):
        mhs = dataMahasiswa[i]
        print(f"[{i + 1}] {mhs[1]}")
        print(f"    NIM      : {mhs[0]}")
        print(f"    Prodi    : {mhs[2]}")
        print(f"    Semester : {mhs[3]}")
        if i < jumlahData - 1:
            garis("-")

    garis("=")
    print(f"Total data: {jumlahData} / {KAPASITAS}")


def cari_data():
    judul("PENCARIAN MAHASISWA")
    nim_dicari = input("Masukkan NIM yang dicari: ").strip()
    indeks = cari_indeks(nim_dicari)

    if indeks != -1:
        mhs = dataMahasiswa[indeks]
        print("Data mahasiswa ditemukan:")
        print(f"NIM      : {mhs[0]}")
        print(f"Nama     : {mhs[1]}")
        print(f"Prodi    : {mhs[2]}")
        print(f"Semester : {mhs[3]}")
    else:
        print("Data mahasiswa tidak ditemukan.")


def hapus_data():
    global jumlahData

    judul("HAPUS DATA MAHASISWA")
    nim_dihapus = input("Masukkan NIM yang dihapus: ").strip()
    indeks = cari_indeks(nim_dihapus)

    if indeks == -1:
        print("Data mahasiswa tidak ditemukan.")
        return

    nama_terhapus = dataMahasiswa[indeks][1]

    # Geser elemen setelah indeks yang dihapus satu posisi ke kiri.
    for i in range(indeks, jumlahData - 1):
        dataMahasiswa[i] = dataMahasiswa[i + 1]

    # Hapus elemen terakhir yang sekarang menjadi duplikat.
    dataMahasiswa.pop()
    jumlahData -= 1

    print(f"Data {nama_terhapus} berhasil dihapus.")


def tampilkan_kapasitas():
    judul("INFORMASI KAPASITAS DATA")
    print(f"Tersimpan : {jumlahData}")
    print(f"Maksimal  : {KAPASITAS}")
    print(f"Sisa      : {KAPASITAS - jumlahData}")


def menu_utama():
    while True:
        judul("PENGELOLAAN DATA MAHASISWA")
        print("1. Tambah Data Mahasiswa")
        print("2. Tampilkan Semua Data Mahasiswa")
        print("3. Cari Mahasiswa Berdasarkan NIM")
        print("4. Hapus Data Mahasiswa")
        print("5. Jumlah dan Kapasitas Data")
        print("6. Keluar")
        garis("=")

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            cari_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            tampilkan_kapasitas()
        elif pilihan == "6":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid (1-6).")

        input("\nTekan Enter untuk lanjut...")


if __name__ == "__main__":
    menu_utama()
