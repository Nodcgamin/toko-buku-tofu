"""admin.py - Menu & fitur admin (flowchart Pg. 3, 8, 9).

menu_admin -> kelola_buku (lihat/tambah/edit/hapus) | kelola_diskon (tambah/edit/hapus)
"""

import inquirer

from data import sesi, daftar_user, daftar_buku, daftar_diskon
from template import TABEL_BUKU_ID, TABEL_DISKON
from user import browse_buku
from utils import clear_terminal, jadikan_rupiah, tampilkan_tabel

KOSONG = object()  # penanda: isian dikosongkan / dibatalkan

# (label, lokasi di dict buku, jenis isian, wajib diisi?)
FIELD_BUKU = [
    ('Judul', ('identitas', 'judul'), 'teks', True),
    ('Pengarang', ('identitas', 'pengarang'), 'teks', True),
    ('Tahun terbit', ('identitas', 'tahun_terbit'), 'teks', False),
    ('Penerbit', ('identitas', 'penerbit'), 'teks', False),
    ('Bahasa', ('identitas', 'bahasa'), 'teks', False),
    ('Seri', ('identitas', 'seri'), 'teks', False),
    ('Genre', ('konten', 'genre'), 'teks', False),
    ('Target usia', ('konten', 'target_usia'), 'teks', False),
    ('Kata kunci (pisahkan dengan koma)', ('konten', 'kata_kunci'), 'daftar', False),
    ('Harga', ('harga',), 'angka', True),
    ('Diskon universal', ('diskon_universal',), 'diskon', False),
]
FIELD_EDIT_BUKU = FIELD_BUKU + [('Tersedia', ('tersedia',), 'bool', False)]


# ---------------------------------------------------------------- helper kecil
def _pilih(pesan, pilihan):
    """Menu inquirer. pilihan = [(teks, nilai)]. Return nilai, None bila Ctrl+C."""
    jawaban = inquirer.prompt([inquirer.List('pilihan', message=pesan, choices=pilihan)])
    return jawaban['pilihan'] if jawaban else None


def _ya(pesan):
    return _pilih(pesan, [('Ya', True), ('Tidak', False)]) is True


def _checkbox(pesan, pilihan, default=None):
    """Pilih banyak. Return list nilai, None bila Ctrl+C."""
    jawaban = inquirer.prompt([
        inquirer.Checkbox('pilihan', message=pesan + ' (spasi = pilih, enter = selesai)',
                          choices=pilihan, default=default or [])
    ])
    return jawaban['pilihan'] if jawaban else None


def _jeda():
    input("\nTekan Enter untuk lanjut...")


def _bersihkan():
    clear_terminal(0, None)


def _buat_id(awalan, daftar):
    """ID berikutnya, mis. 'B004' bila yang terbesar 'B003'."""
    nomor = [int(k[len(awalan):]) for k in daftar if k[len(awalan):].isdigit()]
    return f"{awalan}{max(nomor, default=0) + 1:03d}"


def _persen(nilai):
    return f"{nilai * 100:g}%"


def _minta_persen(pesan):
    """Minta persen diskon (0-100]. Return float, atau None bila kosong/tidak valid."""
    masukan = input(f"{pesan}\n> ").strip().replace(',', '.').rstrip('%')
    if not masukan:
        return None
    try:
        persen = float(masukan)
    except ValueError:
        print("Nominal harus berupa angka!")
        return None
    if not 0 < persen <= 100:
        print("Nominal harus lebih dari 0 dan maksimal 100!")
        return None
    return persen


def _ambil(buku, lokasi):
    nilai = buku
    for kunci in lokasi:
        nilai = nilai[kunci]
    return nilai


def _simpan(buku, lokasi, nilai):
    wadah = buku
    for kunci in lokasi[:-1]:
        wadah = wadah[kunci]
    wadah[lokasi[-1]] = nilai


def _tampil(nilai):
    if isinstance(nilai, bool):
        return 'Ya' if nilai else 'Tidak'
    if isinstance(nilai, int):
        return jadikan_rupiah(nilai)
    if isinstance(nilai, list):
        return ", ".join(nilai) or '-'
    return '-' if nilai is None else str(nilai)


def _baca_nilai(label, jenis, lama=None):
    """Baca satu isian sesuai jenisnya. Return nilainya, atau KOSONG bila dikosongkan/batal."""
    if jenis == 'bool':
        jawab = _pilih(f"{label}?", [('Ya', True), ('Tidak (terjual)', False)])
        return KOSONG if jawab is None else jawab

    if jenis == 'diskon':
        if not daftar_diskon:
            print("(Belum ada diskon, bagian ini dilewati.)")
            return KOSONG
        pilihan = [(f"{i} - {d['nama_diskon']} ({_persen(d['nilai'])})", i) for i, d in daftar_diskon.items()]
        jawab = _checkbox(label, pilihan, default=list(lama or []))
        return KOSONG if jawab is None else (jawab or None)  # tidak ada yang dipilih -> None

    sekarang = f" [sekarang: {_tampil(lama)}]" if lama is not None else ""
    masukan = input(f"{label}{sekarang}\n> ").strip()
    if not masukan:
        return KOSONG
    if jenis == 'angka':
        masukan = masukan.replace('.', '')
        if not masukan.isdigit() or int(masukan) <= 0:
            print("Harus berupa angka lebih dari 0!")
            return KOSONG
        return int(masukan)
    if jenis == 'daftar':
        return [k.strip() for k in masukan.split(',') if k.strip()]
    return masukan


def _default(jenis):
    return {'teks': '-', 'daftar': [], 'angka': None, 'diskon': None, 'bool': True}[jenis]


# ------------------------------------------------------------------ menu_admin
def menu_admin():
    """Menu utama admin. Selesai (return) saat admin memilih Logout."""
    if not sesi['data'] or sesi['data']['role'] != 'admin':
        print("Akses ditolak!")
        return

    while True:
        _bersihkan()
        print("=== MENU ADMIN ===")
        print(f"Halo, {sesi['username']}!\n")
        navigasi = _pilih('Pilih navigasi', [
            ('Kelola buku', 'buku'),
            ('Kelola diskon', 'diskon'),
            ('Logout', 'kembali'),
        ])
        if navigasi in (None, 'kembali'):
            print("Logout...")
            return
        elif navigasi == 'buku':
            kelola_buku()
        elif navigasi == 'diskon':
            kelola_diskon()
        else:
            print("Navigasi tidak ditemukan!")
            _jeda()


# --------------------------------------------------------------- kelola_buku (Pg. 8)
def kelola_buku():
    while True:
        _bersihkan()
        fitur = _pilih('Pilih fitur pengelola buku', [
            ('Lihat & cari buku', 'lihat'),
            ('Tambah buku', 'tambah'),
            ('Edit buku', 'edit'),
            ('Hapus buku', 'hapus'),
            ('Kembali', 'kembali'),
        ])
        if fitur in (None, 'kembali'):
            return
        elif fitur == 'lihat':
            lihat_buku()
        elif fitur == 'tambah':
            tambah_buku()
        elif fitur == 'edit':
            edit_buku()
        elif fitur == 'hapus':
            hapus_buku()


def lihat_buku():
    """browse_buku versi admin (tanpa fitur keranjang)."""
    while True:
        _bersihkan()
        browse_buku(boleh_keranjang=False)
        if _pilih('Pilih aksi', [('Lanjut browsing', True), ('Kembali', False)]) is not True:
            return


def tambah_buku():
    _bersihkan()
    print("=== TAMBAH BUKU === (* wajib diisi; kosongkan isian wajib untuk batal)\n")
    buku = {'identitas': {}, 'konten': {}, 'diskon_universal': None, 'harga': 0, 'tersedia': True}

    for label, lokasi, jenis, wajib in FIELD_BUKU:
        nilai = _baca_nilai(label + (' *' if wajib else ''), jenis)
        if nilai is KOSONG:
            if wajib:
                print(f"{label} wajib diisi. Penambahan buku dibatalkan.")
                _jeda()
                return
            nilai = _default(jenis)
        _simpan(buku, lokasi, nilai)

    idbuku = _buat_id('B', daftar_buku)
    daftar_buku[idbuku] = buku
    print(f"\nBuku ditambahkan! ID: {idbuku}")
    _jeda()


def _pilih_idbuku(pesan):
    """Tampilkan semua buku lalu minta ID. Return ID valid, atau None."""
    if not daftar_buku:
        print("Tidak ada buku!")
        return None
    tampilkan_tabel(daftar_buku, TABEL_BUKU_ID, berhalaman=False)
    idbuku = input(f"\n{pesan} (kosong = batal)\n> ").strip().upper()
    if not idbuku:
        return None
    if idbuku not in daftar_buku:
        print("Buku tidak ditemukan!")
        return None
    return idbuku


def edit_buku():
    _bersihkan()
    idbuku = _pilih_idbuku('Masukkan ID buku yang akan diedit')
    if idbuku is None:
        _jeda()
        return
    buku = daftar_buku[idbuku]

    while True:
        _bersihkan()
        print(f"Mengedit {idbuku}: {buku['identitas']['judul']}\n")
        pilihan = [(f"{label.split(' (')[0]}: {_tampil(_ambil(buku, lokasi))}", i)
                   for i, (label, lokasi, _, _) in enumerate(FIELD_EDIT_BUKU)]
        i = _pilih('Pilih field yang diubah', pilihan + [('Selesai', None)])
        if i is None:
            return

        label, lokasi, jenis, _ = FIELD_EDIT_BUKU[i]
        nilai = _baca_nilai(label, jenis, lama=_ambil(buku, lokasi))
        if nilai is KOSONG:
            print("Tidak ada perubahan.")
        else:
            _simpan(buku, lokasi, nilai)
            print("Perubahan tersimpan!")
        _jeda()


def hapus_buku():
    _bersihkan()
    idbuku = _pilih_idbuku('Masukkan ID buku yang akan dihapus')
    if idbuku is None:
        _jeda()
        return

    judul = daftar_buku[idbuku]['identitas']['judul']
    if not _ya(f"Hapus buku {idbuku} - {judul}?"):
        print("Dibatalkan.")
        _jeda()
        return

    del daftar_buku[idbuku]
    for akun in daftar_user.values():  # buang dari keranjang semua pengguna
        if akun['keranjang'] and idbuku in akun['keranjang']:
            akun['keranjang'].remove(idbuku)
    print("Buku terhapus!")
    _jeda()


# ------------------------------------------------------------- kelola_diskon (Pg. 9)
def kelola_diskon():
    while True:
        _bersihkan()
        print("=== SEMUA DISKON ===")
        tampilkan_tabel(daftar_diskon, TABEL_DISKON, berhalaman=False)
        print()
        aksi = _pilih('Pilih tambah, edit, hapus diskon, atau kembali', [
            ('Tambah diskon', 'tambah'),
            ('Edit diskon', 'edit'),
            ('Hapus diskon', 'hapus'),
            ('Kembali', 'kembali'),
        ])
        if aksi in (None, 'kembali'):
            return
        elif aksi == 'tambah':
            tambah_diskon()
        elif aksi == 'edit':
            edit_diskon()
        elif aksi == 'hapus':
            hapus_diskon()


def _pilih_diskon(pesan):
    if not daftar_diskon:
        print("Belum ada diskon!")
        return None
    return _pilih(pesan, [(f"{i} - {d['nama_diskon']} ({_persen(d['nilai'])})", i)
                          for i, d in daftar_diskon.items()] + [('Kembali', None)])


def _tambah_id(wadah, kunci, iddiskon):
    wadah[kunci] = (wadah[kunci] or []) + [iddiskon]


def _lepas_id(wadah, kunci, iddiskon):
    if wadah[kunci] and iddiskon in wadah[kunci]:
        sisa = [d for d in wadah[kunci] if d != iddiskon]
        wadah[kunci] = sisa or None


def tambah_diskon():
    _bersihkan()
    print("=== TAMBAH DISKON ===\n")

    # 1. kriteria: diskon berlaku untuk apa / siapa
    kriteria = _checkbox('Pilih kriteria diskon', [
        ('Berlaku untuk buku tertentu (diskon universal)', 'buku'),
        ('Diberikan ke pengguna tertentu', 'pengguna'),
    ])
    if not kriteria:
        print("Pilih minimal satu kriteria. Penambahan diskon dibatalkan.")
        _jeda()
        return

    target_buku, target_user = [], []
    if 'buku' in kriteria:
        pilihan = [(f"{i} - {b['identitas']['judul']}", i) for i, b in daftar_buku.items()]
        target_buku = (_checkbox('Pilih buku penerima diskon', pilihan) or []) if pilihan else []
    if 'pengguna' in kriteria:
        pilihan = [(nama, nama) for nama, a in daftar_user.items() if a['role'] == 'pengguna']
        target_user = (_checkbox('Pilih pengguna penerima diskon', pilihan) or []) if pilihan else []

    # 2. nominal
    persen = _minta_persen("Masukkan nominal diskon dalam persen (contoh: 25)")
    if persen is None:
        print("Penambahan diskon dibatalkan.")
        _jeda()
        return
    nama = input("Nama diskon (kosong = otomatis)\n> ").strip() or f"Diskon {persen:g}%"
    durasi = input("Durasi setelah aktivasi (kosong = 7 hari)\n> ").strip() or '7 hari'

    # 3. simpan
    iddiskon = _buat_id('D', daftar_diskon)
    daftar_diskon[iddiskon] = {'nama_diskon': nama, 'nilai': round(persen / 100, 4), 'durasi': durasi}
    for idbuku in target_buku:
        _tambah_id(daftar_buku[idbuku], 'diskon_universal', iddiskon)
    for username in target_user:
        _tambah_id(daftar_user[username], 'diskon_aktif', iddiskon)

    print(f"\nDiskon {iddiskon} disimpan! (buku: {len(target_buku)}, pengguna: {len(target_user)})")
    _jeda()


def edit_diskon():
    _bersihkan()
    iddiskon = _pilih_diskon('Pilih diskon yang akan diedit')
    if iddiskon is None:
        _jeda()
        return
    diskon = daftar_diskon[iddiskon]

    field = _pilih('Pilih field diskon', [
        (f"Nama: {diskon['nama_diskon']}", 'nama_diskon'),
        (f"Nominal: {_persen(diskon['nilai'])}", 'nilai'),
        (f"Durasi: {diskon['durasi']}", 'durasi'),
        ('Kembali', None),
    ])
    if field is None:
        return

    if field == 'nilai':
        persen = _minta_persen("Masukkan nilai baru dalam persen (kosong = batal)")
        if persen is None:
            print("Tidak ada perubahan.")
            _jeda()
            return
        diskon['nilai'] = round(persen / 100, 4)
    else:
        baru = input("Masukkan nilai baru (kosong = batal)\n> ").strip()
        if not baru:
            print("Tidak ada perubahan.")
            _jeda()
            return
        diskon[field] = baru
    print("Nilai diskon baru tersimpan!")
    _jeda()


def hapus_diskon():
    _bersihkan()
    iddiskon = _pilih_diskon('Pilih diskon yang akan dihapus')
    if iddiskon is None:
        _jeda()
        return
    if not _ya(f"Hapus diskon {iddiskon} - {daftar_diskon[iddiskon]['nama_diskon']}?"):
        print("Dibatalkan.")
        _jeda()
        return

    del daftar_diskon[iddiskon]
    for buku in daftar_buku.values():  # bersihkan referensi supaya tidak KeyError di kasir
        _lepas_id(buku, 'diskon_universal', iddiskon)
    for akun in daftar_user.values():
        _lepas_id(akun, 'diskon_aktif', iddiskon)
    print("Diskon dihapus!")
    _jeda()
