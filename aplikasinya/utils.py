from tabulate import tabulate
import inquirer
import time
import os

def clear_terminal(waktu=1, msg="Membersihkan terminal..."):
    if msg != None:
        print(msg)
    time.sleep(waktu)
    os.system('cls' if os.name == 'nt' else 'clear')

def minta_angka(minim=None, maxim=None, msg='Masukkan angka atau /k untuk kembali.'):
    while True:
        try:
            angka = input(f"{msg}\n> ").lower()
            if angka == '/k':
                return
            elif not angka:
                raise ValueError("Masukan tidak boleh kosong!")
            elif not angka.isdigit():
                raise ValueError("Masukan harus berupa angka!")

            angka = int(angka)
            if minim and angka < minim:
                raise ValueError(f"Nilai angka minimal {minim}!")
            elif maxim and angka > maxim:
                raise ValueError(f"Nilai angka maksimal {maxim}!")
            
        except ValueError as e:
            print(e)
            continue
        else:
            return angka

def minta_string(minim=None, maxim=None, msg='Masukkan masukan atau /k untuk kembali.'):
    while True:
        nilai = input(f"{msg}\n> ")
        if nilai == "/k":
            return
        try:
            if not nilai or not nilai.strip():
                raise ValueError("Masukan tidak boleh kosong!")
            elif minim and len(nilai) < minim:
                raise ValueError(f"Panjang minimal {minim} karakter!")
            elif maxim and len(nilai) > maxim:
                raise ValueError(f"Panjang maksimal {maxim} karakter!")
        except ValueError as e:
            print(e)
            continue
        else:
            return nilai

def konfirmasi(msg='Konfirmasi aksi.'):
    pertanyaan = [
        inquirer.List(
            name = 'pilih_konfirmasi',
            message = msg,
            choices = ['Ya', 'Tidak']
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    if not jawaban:
        return
    konfirmasi = jawaban['pilih_konfirmasi']
    if konfirmasi == 'Tidak':
        print("Membatalkan...")
        return False
    return True

def jadikan_rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")

def buat_tabel(data, baris):
    judul = [judul for judul, x in baris]
    kolom = []
    for key, value in data.items():
        isi_kolom = []
        for y, f_lambda in baris:
            isi_kolom.append(f_lambda(key, value))
        kolom.append(isi_kolom)
    return judul, kolom

def tampilkan_tabel(data, baris, isi_perhalaman=10, berhalaman=True, perataan="Horizontal"):
    halaman_ke = 0
    while True:
        nomor_mulai = halaman_ke * isi_perhalaman
        nomor_akhir = nomor_mulai + isi_perhalaman
        judul, data_kolom = buat_tabel(data, baris)
        kolom_halaman = data_kolom[nomor_mulai:nomor_akhir]
        total_halaman = (len(data_kolom) + isi_perhalaman - 1) // isi_perhalaman #hitung halaman dg. // pembulatan ke atas
        halaman_ke = min(halaman_ke, total_halaman - 1)

        if not data_kolom:
            print("Masih kosong!")
            return
        if not berhalaman:
            if perataan == "Vertikal":
                jadikan_vertikal = list(zip(judul, *data_kolom))
                print(tabulate(jadikan_vertikal, "grid"))
                return
            print(tabulate(data_kolom, judul, "grid"))
            return

        print(f"Halaman ke-{halaman_ke + 1}/{total_halaman}")
        if perataan == "Vertikal":
            jadikan_vertikal = list(zip(judul, *kolom_halaman))
            print(tabulate(jadikan_vertikal, "grid"))
        else:
            print(tabulate(kolom_halaman, judul, "grid"))

        aksi = ["Tutup"]
        if halaman_ke > 0:
            aksi.append("Halaman Sebelum")
        if halaman_ke < total_halaman - 1:
            aksi.append("Halaman Setelah")           
        pertanyaan = [
            inquirer.List(
                name = 'pilih_aksi',
                message = 'Pilih aksi untuk melanjutkan.',
                choices = aksi
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if not jawaban:
            return
        
        aksi = jawaban['pilih_aksi']
        if aksi == "Tutup":
            return
        elif aksi == "Halaman Sebelum":
            halaman_ke -= 1
        elif aksi == "Halaman Lanjut":
            halaman_ke += 1
        else:
            print("Berada di ujung halaman!")

def inquirer_promax(items, msg="Silahkan pilih opsi di bawah.", other=False, isi_perhalaman=5, berhalaman=True):
    NEXT = "Selanjutnya"
    PREV = "Sebelumnya"
    total_halaman = (len(items) - 1) // isi_perhalaman + 1
    halaman_ke = 0

    while True:
        start = halaman_ke * isi_perhalaman
        end = halaman_ke + isi_perhalaman
        pilihan = items[start:end]
        if halaman_ke > 0:
            pilihan.append(PREV)
        if halaman_ke < total_halaman - 1:
            pilihan.append(NEXT)

        pertanyaan = [
            inquirer.List(
                name = "memilih",
                message = msg,
                choices = pilihan + ['Kembali'],
                other = other
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if not jawaban:
            return
        terpilih = jawaban['memilih']
        if terpilih == 'Kembali':
            print("Dibatalkan!")
            return
        elif terpilih == 'Selanjutnya':
            halaman_ke += 1
        elif terpilih == 'Sebelumnya':
            halaman_ke -= 1
        else:
            return terpilih