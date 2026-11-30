"""user.py - Menu pengguna (flowchart Pg. 3-7). Semua aksi memakai fungsi di layanan.py."""

import inquirer

import layanan
from data import sesi, daftar_buku
from utils import clear_terminal, jadikan_rupiah


def menu_user():
    """Menu utama pengguna. Selesai (return) saat memilih Logout."""
    while True:
        clear_terminal(0, None)
        data = sesi['data']
        status = 'Aktif' if data['membership']['aktif'] else 'Belum aktif'
        print("=== MENU PENGGUNA ===")
        print(f"Halo, {sesi['username']}! | Saldo: {jadikan_rupiah(data['saldo'])} | Membership: {status}\n")

        jawaban = inquirer.prompt([inquirer.List(
            name='pilih_navigasi',
            message='Pilih navigasi',
            choices=[('Lihat & cari buku', 'buku'), ('Keranjang & bayar', 'bayar'),
                     ('Membership', 'membership'), ('Saldo', 'saldo'), ('Logout', 'kembali')]
        )])
        if not jawaban or jawaban['pilih_navigasi'] == 'kembali':
            print("Logout...")
            return
        navigasi = jawaban['pilih_navigasi']

        if navigasi == 'buku':  # browse_buku_pelanggan
            while True:
                clear_terminal(0, None)
                layanan.tampilkan_buku()
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_aksi',
                    message='Tambah ke keranjang, browsing, atau kembali',
                    choices=[('Tambah ke keranjang', 'keranjang'), ('Lanjut browsing', 'browse'),
                             ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_aksi'] == 'kembali':
                    break
                if jawaban['pilih_aksi'] == 'keranjang':
                    layanan.tambah_keranjang(sesi, daftar_buku)
                    input("\nTekan Enter untuk lanjut...")
                    break  # sesuai flowchart: setelah tambah, selesai

        elif navigasi == 'bayar':  # bayar
            while True:
                clear_terminal(0, None)
                if not sesi['data']['keranjang']:
                    print("Keranjang kamu kosong!")
                    input("\nTekan Enter untuk lanjut...")
                    break
                layanan.tampilkan_keranjang(sesi)
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_aksi',
                    message='Pilih bayar, hapus item, atau kembali',
                    choices=[('Bayar', 'bayar'), ('Hapus item', 'hapus'), ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_aksi'] == 'kembali':
                    break
                elif jawaban['pilih_aksi'] == 'bayar':
                    layanan.pembayaran(sesi)
                else:
                    layanan.hapus_keranjang(sesi)
                input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'membership':  # pelanggan_membership
            clear_terminal(0, None)
            membership = sesi['data']['membership']
            if not membership['aktif']:
                print("Kamu belum join membership!")
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_join', message='Mau join membership?', choices=['Ya', 'Tidak']
                )])
                if jawaban and jawaban['pilih_join'] == 'Ya':
                    layanan.gabung_membership()
            if membership['aktif']:
                print("=== DATA MEMBERSHIP ===")
                print(f"Total hari    : {membership['total_hari'] or 0} hari")
                print(f"Total belanja : {membership['total_belanja'] or 0} transaksi")
            input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'saldo':  # saldo_user
            clear_terminal(0, None)
            layanan.tambah_saldo()
            input("\nTekan Enter untuk lanjut...")

        else:
            print("Navigasi tidak ditemukan!")
            input("\nTekan Enter untuk lanjut...")
