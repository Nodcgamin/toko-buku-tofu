import inquirer

import layanan
from data import sesi
from utils import clear_terminal


def menu_admin():
    """Menu utama admin. Selesai (return) saat memilih Logout."""
    if not sesi['data'] or sesi['data']['role'] != 'admin':
        print("Akses ditolak!")
        return

    while True:
        clear_terminal(0, None)
        print("=== MENU ADMIN ===")
        print(f"Halo, {sesi['username']}!\n")
        jawaban = inquirer.prompt([inquirer.List(
            name='pilih_navigasi',
            message='Pilih navigasi',
            choices=[('Kelola buku', 'buku'), ('Kelola diskon', 'diskon'), ('Logout', 'kembali')]
        )])
        if not jawaban or jawaban['pilih_navigasi'] == 'kembali':
            print("Logout...")
            return
        navigasi = jawaban['pilih_navigasi']

        if navigasi == 'buku':  # kelola_buku
            while True:
                clear_terminal(0, None)
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_fitur',
                    message='Pilih fitur pengelola buku',
                    choices=[('Lihat buku', 'lihat'), ('Tambah buku', 'tambah'), ('Edit buku', 'edit'),
                             ('Hapus buku', 'hapus'), ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_fitur'] == 'kembali':
                    break
                fitur = jawaban['pilih_fitur']
                if fitur == 'lihat':
                    layanan.tampilkan_buku()
                elif fitur == 'tambah':
                    layanan.tambah_buku()
                elif fitur == 'edit':
                    layanan.edit_buku()
                elif fitur == 'hapus':
                    layanan.hapus_buku()
                input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'diskon':  # kelola_diskon
            while True:
                clear_terminal(0, None)
                layanan.tampilkan_diskon()  # semua diskon aktif
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_fitur',
                    message='Pilih tambah, edit, hapus diskon, atau kembali',
                    choices=[('Tambah diskon', 'tambah'), ('Edit diskon', 'edit'),
                             ('Hapus diskon', 'hapus'), ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_fitur'] == 'kembali':
                    break
                fitur = jawaban['pilih_fitur']
                if fitur == 'tambah':
                    layanan.tambah_diskon()
                elif fitur == 'edit':
                    layanan.edit_diskon()
                elif fitur == 'hapus':
                    layanan.hapus_diskon()
                input("\nTekan Enter untuk lanjut...")

        else:
            print("Navigasi tidak ditemukan!")
            input("\nTekan Enter untuk lanjut...")
import inquirer

import layanan
from data import sesi
from utils import clear_terminal


def menu_admin():
    """Menu utama admin. Selesai (return) saat memilih Logout."""
    if not sesi['data'] or sesi['data']['role'] != 'admin':
        print("Akses ditolak!")
        return

    while True:
        clear_terminal(0, None)
        print("=== MENU ADMIN ===")
        print(f"Halo, {sesi['username']}!\n")
        jawaban = inquirer.prompt([inquirer.List(
            name='pilih_navigasi',
            message='Pilih navigasi',
            choices=[('Kelola buku', 'buku'), ('Kelola diskon', 'diskon'), ('Logout', 'kembali')]
        )])
        if not jawaban or jawaban['pilih_navigasi'] == 'kembali':
            print("Logout...")
            return
        navigasi = jawaban['pilih_navigasi']

        if navigasi == 'buku':  # kelola_buku
            while True:
                clear_terminal(0, None)
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_fitur',
                    message='Pilih fitur pengelola buku',
                    choices=[('Lihat buku', 'lihat'), ('Tambah buku', 'tambah'), ('Edit buku', 'edit'),
                             ('Hapus buku', 'hapus'), ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_fitur'] == 'kembali':
                    break
                fitur = jawaban['pilih_fitur']
                if fitur == 'lihat':
                    layanan.tampilkan_buku()
                elif fitur == 'tambah':
                    layanan.tambah_buku()
                elif fitur == 'edit':
                    layanan.edit_buku()
                elif fitur == 'hapus':
                    layanan.hapus_buku()
                input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'diskon':  # kelola_diskon
            while True:
                clear_terminal(0, None)
                layanan.tampilkan_diskon()  # semua diskon aktif
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_fitur',
                    message='Pilih tambah, edit, hapus diskon, atau kembali',
                    choices=[('Tambah diskon', 'tambah'), ('Edit diskon', 'edit'),
                             ('Hapus diskon', 'hapus'), ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_fitur'] == 'kembali':
                    break
                fitur = jawaban['pilih_fitur']
                if fitur == 'tambah':
                    layanan.tambah_diskon()
                elif fitur == 'edit':
                    layanan.edit_diskon()
                elif fitur == 'hapus':
                    layanan.hapus_diskon()
                input("\nTekan Enter untuk lanjut...")

        else:
            print("Navigasi tidak ditemukan!")
            input("\nTekan Enter untuk lanjut...")
