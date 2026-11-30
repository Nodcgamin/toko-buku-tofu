from tabulate import tabulate
import inquirer
import time
import os

def clear_terminal(waktu=1, msg="Membersihkan terminal..."):
    if msg != None:
        print(msg)
    time.sleep(waktu)
    os.system('cls' if os.name == 'nt' else 'clear')

def minta_angka(minim=None, maxim=None, msg='Masukkan angka.'):
    try:
        angka = input(f"{msg}\n> ")
        if not angka:
            raise ValueError("Masukan tidak boleh kosong!")
        elif not angka.isdigit():
            raise ValueError("Masukan harus berupa angka!")

        angka = int(angka)
        if minim is not None and angka < minim: #"is not None" supaya minim=0 tetap dicek
            raise ValueError(f"Nilai angka minimal {minim}!")
        elif maxim is not None and angka > maxim:
            raise ValueError(f"Nilai angka maksimal {maxim}!")
        
    except ValueError as e:
        print(e)
        return None

    else:
        return angka

def validasi_input(msg='Masukkan input.'):
    nilai = input(f"{msg}\n> ").strip()
    if not nilai:
        print("Nilai tidak boleh kosong!")
        return None
    return nilai #dulu tidak mengembalikan nilai, jadi pemanggil selalu menerima None

def konfirmasi(msg='Konfirmasi aksi.'):
    pertanyaan = [
        inquirer.List(
            name = 'pilih_konfirmasi',
            message = msg,
            choices = ['Ya', 'Tidak']
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    if not jawaban or jawaban['pilih_konfirmasi'] == 'Tidak': #cek None dulu sebelum membuka isinya
        print("Membatalkan...")
        return None
    return jawaban['pilih_konfirmasi']

def jadikan_rupiah(angka):
    return "Rp" + f"{int(round(angka)):,}".replace(",", ".") #int() agar float tidak tampil desimal

def buat_tabel(data, baris):
    judul = [judul for judul, x in baris]
    kolom = []
    for key, value in data.items():
        isi_kolom = []
        for y, f_lambda in baris:
            isi_kolom.append(f_lambda(key, value))
        kolom.append(isi_kolom)
    return judul, kolom

def tampilkan_tabel(data, baris, kapasitas_halaman=10, berhalaman=True):
    judul, data_kolom = buat_tabel(data, baris)
    if not data_kolom:
        print("Masih kosong!")
        return

    if not berhalaman:
        print(tabulate(data_kolom, judul, "grid"))
        return

    total_halaman = (len(data_kolom) + kapasitas_halaman - 1) // kapasitas_halaman #hitung halaman dg. // pembulatan ke atas
    halaman_ke = 0
    while True:
        nomor_mulai = halaman_ke * kapasitas_halaman
        nomor_akhir = nomor_mulai + kapasitas_halaman
        kolom_halaman = data_kolom[nomor_mulai:nomor_akhir]

        print(f"Halaman ke-{halaman_ke + 1}/{total_halaman}") #+1 supaya mulai dari 1, bukan 0
        print(tabulate(kolom_halaman, judul, "grid"))

        pilihan_aksi = ["Halaman Sebelum", "Halaman Setelah", "Tutup"]
        pertanyaan = [
            inquirer.List(
                name = 'pilih_aksi',
                message = 'Pilih aksi untuk melanjutkan.',
                choices = pilihan_aksi
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)

        if not jawaban or jawaban['pilih_aksi'] == "Tutup": #cek None dulu sebelum membuka isinya
            return
        aksi = jawaban['pilih_aksi']
        if aksi == "Halaman Sebelum" and halaman_ke > 0:
            halaman_ke -= 1
        elif aksi == "Halaman Setelah" and halaman_ke < total_halaman - 1: #nama harus sama dengan pilihan_aksi
            halaman_ke += 1
        else:
            print("Berada di ujung halaman!")