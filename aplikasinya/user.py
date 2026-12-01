"""user.py - Menu pengguna (flowchart Pg. 3-7). Semua aksi memakai fungsi di layanan.py dan pembayaran.py."""

import inquirer

import layanan
import pembayaran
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
                     ('Membership', 'membership'), ('Saldo', 'saldo'),
                     ('Riwayat transaksi', 'riwayat'), ('Logout', 'kembali')]
        )])
        if not jawaban or jawaban['pilih_navigasi'] == 'kembali':
            print("Logout...")
            return
        navigasi = jawaban['pilih_navigasi']

        if navigasi == 'buku':  # browse_buku_pelanggan
            while True:
                clear_terminal(0, None)
                jawaban = inquirer.prompt([inquirer.List(
                    name='pilih_aksi',
                    message='Telusuri buku, tambah ke keranjang, atau kembali',
                    choices=[('Telusuri buku', 'telusuri'), ('Tambah ke keranjang', 'keranjang'),
                             ('Kembali', 'kembali')]
                )])
                if not jawaban or jawaban['pilih_aksi'] == 'kembali':
                    break
                if jawaban['pilih_aksi'] == 'telusuri':
                    layanan.telusuri_buku()
                else:
                    layanan.tambah_keranjang(sesi, daftar_buku)
                    input("\nTekan Enter untuk lanjut...")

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
                    pembayaran.pembayaran(sesi)
                else:
                    layanan.hapus_keranjang(sesi)
                input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'membership':  # pelanggan_membership
            clear_terminal(0, None)
            pembayaran.membership(sesi)
            input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'saldo':  # saldo_user
            clear_terminal(0, None)
            pembayaran.tambah_saldo(sesi)
            input("\nTekan Enter untuk lanjut...")

        elif navigasi == 'riwayat':
            clear_terminal(0, None)
            pembayaran.riwayat_pengguna(sesi)
            input("\nTekan Enter untuk lanjut...")

        else:
            print("Navigasi tidak ditemukan!")
            input("\nTekan Enter untuk lanjut...")