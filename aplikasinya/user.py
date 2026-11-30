"""user.py - Menu & fitur pengguna (flowchart Pg. 3-7).

menu_user -> browse_buku_pelanggan | bayar | pelanggan_membership | saldo_user
Keranjang & pembayaran memakai fungsi yang sudah ada di layanan.py.
"""

import inquirer

import layanan
from data import sesi, daftar_buku
from template import TABEL_BUKU_ID
from utils import clear_terminal, jadikan_rupiah, tampilkan_tabel


# ---------------------------------------------------------------- helper kecil
def _pilih(pesan, pilihan):
    """Menu inquirer. pilihan = [(teks, nilai)]. Return nilai, None bila Ctrl+C."""
    jawaban = inquirer.prompt([inquirer.List('pilihan', message=pesan, choices=pilihan)])
    return jawaban['pilihan'] if jawaban else None


def _jeda():
    input("\nTekan Enter untuk lanjut...")


def _bersihkan():
    clear_terminal(0, None)


# ------------------------------------------------------------------ menu_user
def menu_user():
    """Menu utama pengguna. Selesai (return) saat pengguna memilih Logout."""
    while True:
        _bersihkan()
        data = sesi['data']
        status = 'Aktif' if data['membership']['aktif'] else 'Belum aktif'
        print("=== MENU PENGGUNA ===")
        print(f"Halo, {sesi['username']}! | Saldo: {jadikan_rupiah(data['saldo'])} | Membership: {status}\n")

        navigasi = _pilih('Pilih navigasi', [
            ('Lihat & cari buku', 'buku'),
            ('Keranjang & bayar', 'bayar'),
            ('Membership', 'membership'),
            ('Saldo', 'saldo'),
            ('Logout', 'kembali'),
        ])
        if navigasi in (None, 'kembali'):
            print("Logout...")
            return
        elif navigasi == 'buku':
            browse_buku_pelanggan()
        elif navigasi == 'bayar':
            bayar()
        elif navigasi == 'membership':
            pelanggan_membership()
        elif navigasi == 'saldo':
            saldo_user()
        else:
            print("Navigasi tidak ditemukan!")
            _jeda()


# ------------------------------------------------------------- browse buku (Pg. 4)
def browse_buku(boleh_keranjang=True):
    """Satu putaran browse: baca masukan lalu tampilkan buku yang sesuai.

    Masukan: kosong = semua | /a = filter pengarang | /g = filter genre
             | /c ID = tambah ke keranjang | teks lain = cari kata di judul
    Return True bila ada buku yang dimasukkan ke keranjang, selain itu False.
    (admin memanggil dengan boleh_keranjang=False)
    """
    if not daftar_buku:
        print("Tidak ada buku!")
        return False

    petunjuk = "Kosong = semua buku | /a = filter pengarang | /g = filter genre"
    if boleh_keranjang:
        petunjuk += " | /c ID = tambah ke keranjang"
    print(petunjuk + "\nAtau ketik kata untuk mencari judul.")
    masukan = input("> ").strip()

    if masukan.lower().startswith('/c'):
        if not boleh_keranjang:
            print("Perintah /c hanya untuk pengguna.")
            return False
        return tambah_ke_keranjang(masukan[2:].strip().upper())

    if not masukan:
        hasil = daftar_buku
    elif masukan.lower() == '/a':
        pengarang = _pilih('Pilih pengarang', [
            (nama, nama) for nama in sorted({b['identitas']['pengarang'] for b in daftar_buku.values()})
        ] + [('Kembali', None)])
        if pengarang is None:
            return False
        hasil = {k: b for k, b in daftar_buku.items() if b['identitas']['pengarang'] == pengarang}
    elif masukan.lower() == '/g':
        genre = _pilih('Pilih genre', [
            (nama, nama) for nama in sorted({b['konten']['genre'] for b in daftar_buku.values()})
        ] + [('Kembali', None)])
        if genre is None:
            return False
        hasil = {k: b for k, b in daftar_buku.items() if b['konten']['genre'] == genre}
    else:
        kata = masukan.lower()
        hasil = {k: b for k, b in daftar_buku.items() if kata in b['identitas']['judul'].lower()}
        if not hasil:
            print("Buku tidak ditemukan!")
            return False

    print(f"\nMenampilkan {len(hasil)} buku:")
    tampilkan_tabel(hasil, TABEL_BUKU_ID, berhalaman=False)
    return False


def tambah_ke_keranjang(idbuku):
    """Masukkan buku ber-ID idbuku ke keranjang sesi. Return True bila berhasil."""
    if idbuku not in daftar_buku:
        print(f"Buku dengan ID '{idbuku}' tidak ditemukan!")
        return False
    if not daftar_buku[idbuku]['tersedia']:
        print("Buku ini sudah terjual dan tidak bisa ditambahkan!")
        return False

    if sesi['data']['keranjang'] is None:  # akun lama bisa saja berisi None
        sesi['data']['keranjang'] = []
    keranjang = sesi['data']['keranjang']

    if idbuku in keranjang:
        print("Buku sudah ada di keranjang!")
        return False
    keranjang.append(idbuku)
    print(f"Buku {daftar_buku[idbuku]['identitas']['judul']} telah masuk ke keranjang!")
    return True


def browse_buku_pelanggan():
    """Browse buku, lalu tambah ke keranjang / lanjut browsing / kembali."""
    while True:
        _bersihkan()
        if not daftar_buku:
            print("Tidak ada buku!")
            _jeda()
            return

        if browse_buku():          # /c ID berhasil -> selesai (sesuai flowchart)
            _jeda()
            return

        aksi = _pilih('Pilih aksi', [
            ('Tambah ke keranjang', 'keranjang'),
            ('Lanjut browsing', 'browse'),
            ('Kembali', 'kembali'),
        ])
        if aksi in (None, 'kembali'):
            return
        elif aksi == 'keranjang':
            idbuku = input("Masukkan ID buku (contoh: B001)\n> ").strip().upper()
            tambah_ke_keranjang(idbuku)
            _jeda()
            return
        # aksi == 'browse' -> ulangi


# ------------------------------------------------------------------ bayar (Pg. 5)
def bayar():
    """Tampilkan keranjang, lalu bayar / hapus item / kembali.

    Perhitungan harga, diskon & pengurangan saldo ada di layanan.pembayaran().
    """
    while True:
        _bersihkan()
        if not sesi['data']['keranjang']:
            print("Keranjang kamu kosong!")
            _jeda()
            return

        layanan.tampilkan_keranjang(sesi)
        aksi = _pilih('Pilih bayar, hapus item, atau kembali', [
            ('Bayar', 'bayar'),
            ('Hapus item', 'hapus'),
            ('Kembali', 'kembali'),
        ])
        if aksi in (None, 'kembali'):
            return
        elif aksi == 'bayar':
            layanan.pembayaran(sesi)
            _jeda()
        elif aksi == 'hapus':
            layanan.hapus_keranjang(sesi)
            _jeda()


# ------------------------------------------------------------ membership (Pg. 6)
def pelanggan_membership():
    """Tampilkan data membership; bila belum join, tawarkan untuk join."""
    _bersihkan()
    membership = sesi['data']['membership']

    if not membership['aktif']:
        print("Kamu belum join membership!")
        if _pilih('Mau join membership?', [('Ya', True), ('Tidak', False)]) is not True:
            return
        membership['aktif'] = True
        print("Berhasil join membership!\n")

    print("=== DATA MEMBERSHIP ===")
    print("Status        : Aktif")
    print(f"Total hari    : {membership['total_hari'] or 0} hari")
    print(f"Total belanja : {membership['total_belanja'] or 0} transaksi")
    _jeda()


# --------------------------------------------------------------- saldo (Pg. 7)
def saldo_user():
    """Tambah saldo pengguna."""
    _bersihkan()
    data = sesi['data']
    print(f"Saldo awal: {jadikan_rupiah(data['saldo'])}")

    masukan = input("Masukkan nominal tambah saldo (kosong = batal)\n> ").strip().replace('.', '')
    if not masukan:
        print("Dibatalkan.")
    elif not masukan.isdigit() or int(masukan) <= 0:
        print("Nominal harus berupa angka lebih dari 0!")
    else:
        data['saldo'] += int(masukan)
        print("Saldo tersimpan!")
        print(f"Saldo sekarang: {jadikan_rupiah(data['saldo'])}")
    _jeda()
