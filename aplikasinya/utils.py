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
            angka = input(f"{msg}\n> ").strip().lower()
            if angka == '/k':
                return
            elif not angka:
                raise ValueError("Masukan tidak boleh kosong!")
            elif not angka.isdigit():
                raise ValueError("Masukan harus berupa angka!")

            angka = int(angka)
            if minim is not None and angka < minim:
                raise ValueError(f"Nilai angka minimal {minim}!")
            elif maxim is not None and angka > maxim:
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
            return nilai.strip()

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
    return "Rp" + f"{int(round(angka)):,}".replace(",", ".")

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
        if not data_kolom:
            print("Masih kosong!")
            return
        kolom_halaman = data_kolom[nomor_mulai:nomor_akhir]
        total_halaman = (len(data_kolom) + isi_perhalaman - 1) // isi_perhalaman #hitung halaman dg. // pembulatan ke atas

        if not berhalaman:
            if perataan == "Vertikal":
                jadikan_vertikal = list(zip(judul, *data_kolom))
                print(tabulate(jadikan_vertikal, tablefmt="grid"))
                return
            print(tabulate(data_kolom, judul, "grid"))
            return

        print(f"Halaman ke-{halaman_ke + 1}/{total_halaman}")
        if perataan == "Vertikal":
            jadikan_vertikal = list(zip(judul, *kolom_halaman))
            print(tabulate(jadikan_vertikal, tablefmt="grid"))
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

        pilihan_aksi = jawaban['pilih_aksi']
        if pilihan_aksi == "Tutup":
            return
        elif pilihan_aksi == "Halaman Sebelum":
            halaman_ke -= 1
        elif pilihan_aksi == "Halaman Setelah":
            halaman_ke += 1

def inquirer_promax(items, msg="Silahkan pilih opsi di bawah.", other=False, isi_perhalaman=5, berhalaman=True):
    NEXT = "Selanjutnya"
    PREV = "Sebelumnya"
    total_halaman = max((len(items) - 1) // isi_perhalaman + 1, 1)
    halaman_ke = 0

    detail_message = f"{msg} (hal. {halaman_ke + 1}/{total_halaman})" if berhalaman else f"{msg}"

    while True:
        start = halaman_ke * isi_perhalaman
        end = start + isi_perhalaman
        pilihan = items[start:end]
        if halaman_ke > 0:
            pilihan.append(PREV)
        if halaman_ke < total_halaman - 1:
            pilihan.append(NEXT)

        pertanyaan = [
            inquirer.List(
                name = "memilih",
                message = detail_message,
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
        elif terpilih == NEXT:
            halaman_ke += 1
        elif terpilih == PREV:
            halaman_ke -= 1
        else:
            return terpilih