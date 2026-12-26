# ============================================================
# PROYEK 4 - PENGELOLAAN DATA MAHASISWA
# Mata Kuliah: Logika dan Algoritma
# Kapasitas maksimum: 50 mahasiswa
# Versi: Super Ringkas (Pas untuk layar HP)
# ============================================================

KAPASITAS = 50
LEBAR = 30
dataMahasiswa = []
jumlahData = 0


def garis(karakter="="):
    print(karakter * LEBAR)


def judul(teks):
    garis("=")
    print(teks.center(LEBAR))
    garis("=")


def cari_indeks(nim_dicari):
    for i in range(jumlahData):
        if dataMahasiswa[i][0] == nim_dicari:
            return i
    return -1


def tambah_data():
    global jumlahData
    judul("TAMBAH DATA MAHASISWA")

    if jumlahData >= KAPASITAS:
        print("Kapasitas penuh (maks 50).")
        return

    nim = input("NIM      : ").strip()
    if nim == "":
        print("NIM tidak boleh kosong.")
        return

    if cari_indeks(nim) != -1:
        print("NIM sudah terdaftar.")
        return

    nama = input("Nama     : ").strip()
    prodi = input("Prodi    : ").strip()

    if nama == "" or prodi == "":
        print("Nama & Prodi wajib diisi.")
        return

    try:
        semester = int(input("Semester : "))
        if semester < 1:
            print("Semester minimal 1.")
            return
    except ValueError:
        print("Semester harus angka.")
        return

    dataMahasiswa.append([nim, nama, prodi, semester])
    jumlahData += 1
    print("Data berhasil ditambahkan.")


def tampilkan_data():
    judul("DAFTAR MAHASISWA")

    if jumlahData == 0:
        print("Belum ada data.")
        return

    for i in range(jumlahData):
        mhs = dataMahasiswa[i]
        print(f"[{i + 1}] {mhs[1]}")
        print(f"NIM   : {mhs[0]}")
        print(f"Prodi : {mhs[2]}")
        print(f"Smt   : {mhs[3]}")
        if i < jumlahData - 1:
            garis("-")

    garis("=")
    print(f"Total: {jumlahData} / {KAPASITAS}")


def cari_data():
    judul("CARI MAHASISWA")
    nim_dicari = input("NIM dicari: ").strip()
    indeks = cari_indeks(nim_dicari)

    if indeks != -1:
        mhs = dataMahasiswa[indeks]
        print("Ditemukan:")
        print(f"NIM   : {mhs[0]}")
        print(f"Nama  : {mhs[1]}")
        print(f"Prodi : {mhs[2]}")
        print(f"Smt   : {mhs[3]}")
    else:
        print("Data tidak ditemukan.")


def hapus_data():
    global jumlahData
    judul("HAPUS DATA")
    nim_dihapus = input("NIM dihapus: ").strip()
    indeks = cari_indeks(nim_dihapus)

    if indeks == -1:
        print("Data tidak ditemukan.")
        return

    nama_terhapus = dataMahasiswa[indeks][1]
    for i in range(indeks, jumlahData - 1):
        dataMahasiswa[i] = dataMahasiswa[i + 1]
    dataMahasiswa.pop()
    jumlahData -= 1
    print(f"Data {nama_terhapus} dihapus.")


def tampilkan_kapasitas():
    judul("KAPASITAS DATA")
    print(f"Tersimpan : {jumlahData}")
    print(f"Maksimal  : {KAPASITAS}")
    print(f"Sisa      : {KAPASITAS - jumlahData}")


def menu_utama():
    while True:
        judul("DATA MAHASISWA")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Cari NIM")
        print("4. Hapus Data")
        print("5. Cek Kapasitas")
        print("6. Keluar")
        garis("=")

        pilihan = input("Pilih (1-6): ").strip()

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
            print("Program selesai.")
            break
        else:
            print("Pilihan salah (1-6).")

        input("\nTekan Enter...")


if __name__ == "__main__":
    menu_utama()
