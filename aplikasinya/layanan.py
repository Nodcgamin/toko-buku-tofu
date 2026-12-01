import inquirer

from data import daftar_buku, daftar_diskon, daftar_user
from template import TABEL_KERANJANG, TABEL_BUKU, TABEL_DETAIL_BUKU, FIELD_BUKU
from utils import clear_terminal, konfirmasi, tampilkan_tabel, minta_angka, minta_string, inquirer_promax

# pilihan pengurutan: kode -> (kunci, menurun). Tuple dipakai agar pasangan tidak berubah.
OPSI_URUT = {
    'tanpa': None,
    'termurah': ('harga', False),
    'termahal': ('harga', True),
    'az': ('judul', False),
    'terbaru': ('tahun_terbit', True),
}

def tampilkan_keranjang(sesi):
    if not sesi['data']['keranjang']:
        print("Keranjang masih kosong!")
        return
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_KERANJANG, berhalaman=False)

def tambah_keranjang(sesi, daftar):
    if sesi['data']['keranjang'] is None:
        sesi['data']['keranjang'] = []
    keranjang = sesi['data']['keranjang']
    pilihan = [(isi['judul'], idbuku) for idbuku, isi in daftar.items()
               if idbuku not in keranjang and isi['tersedia']]
    if not pilihan:
        print("Tidak ada buku yang bisa ditambahkan!")
        return
    idbuku = inquirer_promax(pilihan, msg='Pilih buku untuk ditambah ke keranjang')
    if not idbuku:
        return
    keranjang.append(idbuku)
    print(f"\nBuku {daftar_buku[idbuku]['judul']} telah masuk ke keranjang!")

def hapus_keranjang(sesi):
    keranjang = sesi['data']['keranjang']
    pilihan = [(daftar_buku[idbuku]['judul'], idbuku) for idbuku in keranjang if idbuku in daftar_buku]
    if not pilihan:
        print("Keranjang masih kosong!")
        return
    idbuku = inquirer_promax(pilihan, msg="Pilih buku untuk dihapus.")
    if not idbuku:
        return
    keranjang.remove(idbuku)
    print(f"\nBuku {daftar_buku[idbuku]['judul']} dihapus dari keranjang!")

def tampilkan_buku(daftar):
    if not daftar:
        print("Tidak ada buku di etalase!")
        return
    tampilkan_tabel(daftar, TABEL_BUKU)

def saring_buku(metode_saring):
    """Return dict buku hasil saring, {} bila tidak ada yang cocok, None bila dibatalkan."""
    if metode_saring == "Tampilkan Semua Buku":
        return daftar_buku
    kolom = metode_saring.lower().split()[1]  # "Cari Judul" -> 'judul'
    bisa_dicari = sorted(set(value[kolom] for value in daftar_buku.values()))  # set: buang duplikat
    cari = inquirer_promax(bisa_dicari, msg=f"Pilih {kolom} atau ketik potongan kata di 'Other'.", other=True)
    if not cari:
        return None
    cari = cari.lower()
    return {key: value for key, value in daftar_buku.items() if cari in value[kolom].lower()}

def urutkan_buku(daftar, kunci, menurun=False):
    """Insertion sort manual. Return dict baru dengan urutan sesuai kunci."""
    def nilai(buku):
        isi = buku[kunci]
        return isi.lower() if isinstance(isi, str) else isi

    item = list(daftar.items())
    for i in range(1, len(item)):
        sekarang = item[i]
        j = i - 1
        while j >= 0 and ((nilai(item[j][1]) < nilai(sekarang[1])) if menurun else (nilai(item[j][1]) > nilai(sekarang[1]))):
            item[j + 1] = item[j]
            j -= 1
        item[j + 1] = sekarang
    return dict(item)

def pilih_buku(daftar, msg="Pilih buku."):
    pilihan = [(value['judul'], key) for key, value in daftar.items()]
    idbuku = inquirer_promax(pilihan, msg)
    if not idbuku:
        return
    return idbuku

def telusuri_buku():
    while True:
        clear_terminal()
        print("""
PETUNJUK PENELUSURAN
1. Pilih metode saring atau tampilkan semua,
2. Jika memilih metode saring, bisa memilih dari daftar atau,
3. Langsung mengetik di 'Other'.
4. Setelah itu pilih urutan tampilan buku.
""")
        saring_tersedia = ["Tampilkan Semua Buku", "Cari Judul", "Cari Pengarang", "Cari Bahasa", "Cari Genre"]
        metode_saring = inquirer_promax(saring_tersedia, msg="Pilih metode saring")
        if not metode_saring:
            return
        daftar_tersaring = saring_buku(metode_saring)
        if daftar_tersaring is None:
            continue
        if not daftar_tersaring:
            print("\nBuku tidak ditemukan!")
            input("Tekan Enter untuk kembali.\n> ")
            continue

        kode_urut = inquirer_promax(
            [("Tanpa urutan", 'tanpa'), ("Harga termurah", 'termurah'), ("Harga termahal", 'termahal'),
             ("Judul A-Z", 'az'), ("Terbit terbaru", 'terbaru')],
            msg="Urutkan berdasarkan")
        if not kode_urut:
            continue
        if OPSI_URUT[kode_urut]:
            kunci, menurun = OPSI_URUT[kode_urut]
            daftar_tersaring = urutkan_buku(daftar_tersaring, kunci, menurun)

        tampilkan_buku(daftar_tersaring)
        while True:
            cek_detail = inquirer_promax(["Cek Detail Buku"], msg="Mau cek detail buku?", berhalaman=False)
            if not cek_detail:
                return
            idbuku = pilih_buku(daftar_tersaring)
            if not idbuku:
                return
            tampilkan_tabel({idbuku:daftar_buku[idbuku]}, TABEL_DETAIL_BUKU, perataan="Vertikal", berhalaman=False)
            input("\nTekan Enter untuk menutup.")

def pilih_diskon_buku():
    """Pilih diskon universal untuk sebuah buku. Return list kode, atau None bila dibatalkan."""
    if not daftar_diskon:
        return []
    jawaban = inquirer.prompt([inquirer.Checkbox(
        name='diskon',
        message='Pilih diskon (spasi untuk memilih, Enter untuk selesai)',
        choices=[(isi['nama_diskon'], kode) for kode, isi in daftar_diskon.items()]
    )])
    if jawaban is None:
        return None
    return jawaban['diskon']

def minta_field_buku(key, label):
    """Return nilai field. None = dibatalkan (False dan [] adalah nilai yang sah)."""
    msg = f"Masukkan {label} buku, atau /k untuk batal."
    if key == 'kata_kunci':
        while True:
            mentahan = minta_string(maxim=255, msg=f"Masukkan {label} dipisahkan koma, atau /k untuk batal.")
            if mentahan is None:
                return None
            nilai = [kata.strip() for kata in mentahan.split(',') if kata.strip()]
            if nilai:
                return nilai
            print("Minimal satu kata kunci!")
    elif key == 'target_usia':
        return inquirer_promax(['Umum', 'Remaja', 'Dewasa'], msg="Pilih target usia.", berhalaman=False)
    elif key == 'diskon_universal':
        return pilih_diskon_buku()
    elif key == 'tersedia':
        pilih = inquirer_promax([("Tersedia", 'ya'), ("Habis", 'tidak')], msg="Pilih ketersediaan.", berhalaman=False)
        if pilih is None:
            return None
        return pilih == 'ya'
    elif key in ['tahun_terbit', 'seri', 'harga']:
        return minta_angka(minim=1, msg=msg)
    return minta_string(maxim=255, msg=msg)

def buat_id_buku():
    if not daftar_buku:
        return 'B001'
    return f"B{max(int(idbuku[1:]) for idbuku in daftar_buku) + 1:03d}"

def tambah_buku():
    buku_baru = {}
    for key, value in FIELD_BUKU.items():
        if key == 'tersedia':
            buku_baru[key] = True  # buku baru otomatis tersedia
            continue
        print("")
        nilai = minta_field_buku(key, value)
        if nilai is None:
            print("Penambahan buku dibatalkan!")
            return
        buku_baru[key] = nilai
    tampilkan_tabel({'baru': buku_baru}, TABEL_DETAIL_BUKU, perataan="Vertikal", berhalaman=False)
    if not konfirmasi(msg="Data buku sudah benar?"):
        print("Penambahan buku dibatalkan!")
        return
    daftar_buku[buat_id_buku()] = buku_baru
    print(f"{buku_baru['judul']} ditambahkan ke daftar buku!")

def edit_buku():
    idbuku = pilih_buku(daftar_buku)
    if not idbuku:
        return
    field = inquirer_promax([(label, key) for key, label in FIELD_BUKU.items()],
                            msg="Pilih field yang ingin diedit.")
    if not field:
        return
    nilai = minta_field_buku(field, FIELD_BUKU[field])
    if nilai is None:
        return
    print(f"Yakin ingin mengubah {field} dari {daftar_buku[idbuku][field]} menjadi {nilai}?")
    if not konfirmasi():
        return
    daftar_buku[idbuku][field] = nilai
    print(f"{field} berhasil diubah!")

def hapus_buku():
    idbuku = pilih_buku(daftar_buku)
    if not idbuku:
        return
    print(f"Yakin ingin menghapus {daftar_buku[idbuku]['judul']}?")
    if not konfirmasi():
        return
    judul = daftar_buku[idbuku]['judul']
    del daftar_buku[idbuku]
    for isi in daftar_user.values():  # buku yang dihapus juga keluar dari semua keranjang
        if isi['keranjang'] and idbuku in isi['keranjang']:
            isi['keranjang'].remove(idbuku)
    print(f"{judul} berhasil dihapus!")