from data import daftar_buku
from template import TABEL_KERANJANG, TABEL_BUKU, TABEL_DETAIL_BUKU, FIELD_BUKU
from utils import clear_terminal, konfirmasi, tampilkan_tabel, minta_angka, minta_string, inquirer_promax

def tampilkan_keranjang(sesi):
    if not sesi['data']['keranjang']:
        print("Keranjang masih kosong!")
        return
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_KERANJANG)

def tambah_keranjang(sesi, daftar):
    pilihan = [isi['judul'] for idbuku, isi in daftar.items() if idbuku not in sesi['data']['keranjang']] + ['Kembali']
    jawaban = inquirer_promax(pilihan, msg='Pilih buku untuk ditambah ke keranjang')
    for idbuku in daftar_buku:
        if jawaban == daftar_buku[idbuku]['judul']:
            buku = idbuku
    if not jawaban or jawaban == 'Kembali':
        return
    sesi['data']['keranjang'].append(buku)
    print(f"\nBuku {jawaban} telah masuk ke keranjang!")

def hapus_keranjang(sesi):
    pilihan = [daftar_buku[idbuku]['judul'] for idbuku in sesi['data']['keranjang'] ] + ['Kembali']
    jawaban = inquirer_promax(pilihan, msg="Pilihan buku untuk dihapus.")
    if not jawaban or jawaban == 'Kembali':
        return
    for idbuku in daftar_buku:
        if jawaban == daftar_buku[idbuku]['judul']:
            sesi['data']['keranjang'].remove(idbuku)
            print(f"\nBuku {jawaban['pilih_buku']} dihapus dari keranjang!")

def tampilkan_buku(daftar_buku):
    if not daftar_buku:
        print("Tidak ada buku di etalase!")
        clear_terminal("Mengembalikan ke navigasi...")
        return
    tampilkan_tabel(daftar_buku, TABEL_BUKU)

def saring_buku(metode_saring):
    daftar_tersaring = {}
    if metode_saring == "Tampilkan Semua Buku":
        return daftar_buku
    else:
        metode_saring = metode_saring.lower().split()
        bisa_dicari = list(set([value[metode_saring[1]] for value in daftar_buku.values()]))
        cari = inquirer_promax(bisa_dicari, msg=f"Masukkan {metode_saring[1]} atau potongan kata di dalamnya.", other=True)
        for key, value in daftar_buku.items():
            if cari in value[metode_saring[1]].lower():
                daftar_tersaring.update({key:value})
        return daftar_tersaring

def pilih_buku(daftar_buku, msg="Pilih buku."):
    pilihan = [(value['judul'], key) for key, value in daftar_buku.items()]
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
""")
        daftar_tersaring = {}
        saring_tersedia = ["Tampilkan Semua Buku", "Cari Judul", "Cari Pengarang", "Cari Bahasa", "Cari Genre"]
        metode_saring = inquirer_promax(saring_tersedia, msg="Pilih metode saring")
        if not metode_saring:
            return
        daftar_tersaring = saring_buku(metode_saring)
        if not daftar_tersaring:
            print("\nBuku tidak ditemukan!")
            input("Masukkan apan saja untuk kembali.\n> ")
            continue
        tampilkan_buku(daftar_tersaring)
        while True:
            cek_detail = inquirer_promax(["Cek Detail Buku"], msg="Mau cek detail buku?")
            if not cek_detail or cek_detail == "Kembali":
                return
            if cek_detail == "Cek Detail Buku":
                idbuku = pilih_buku(daftar_tersaring)
                tampilkan_tabel({idbuku:daftar_buku[idbuku]}, TABEL_DETAIL_BUKU, perataan="Vertikal", berhalaman=False) 
                input("\nMasukkan apa saja untuk menutup.")

def minta_field_buku(key, label):
    msg=f"Masukkan {label} buku, atau /k untuk batal."
    if key == 'kata_kunci':
        while True:
            mentahan = minta_string(maxim=255, msg=f"Masukkan {label} dipisahkan koma, atau /k untuk batal.")
            if mentahan is None:
                nilai = None
                break
            nilai = [kata.strip() for kata in mentahan.split(',') if kata.strip()]
            if nilai:
                break
            print("Minimal satu kata kunci!")
    elif key == 'diskon_universal':
        nilai = []
    elif key in ['tahun_terbit','seri','harga']:
        nilai = minta_angka(minim=1, msg=msg)
    else:
        nilai = minta_string(maxim=255, msg=msg)
    return nilai

def tambah_buku():
    buku_baru = {}
    for key, value in FIELD_BUKU.items():
        nilai = minta_field_buku(key, value)
        if nilai is None:
            print("Penambahan buku dibatalkan!")
            return
        buku_baru.update({key:nilai})
    tampilkan_tabel(buku_baru, TABEL_DETAIL_BUKU, perataan="Vertikal", berhalaman=False) 
    tambahkan = konfirmasi(msg="Data buku sudah benar?")
    daftar_buku.append(buku_baru)
    print(f"{buku_baru['judul']} ditambahkan ke daftar buku!")

def edit_buku():
    idbuku = pilih_buku(daftar_buku)
    if not idbuku:
        return
    field = inquirer_promax([key for key in FIELD_BUKU], msg="Pilih field yang ingin diedit atau kembali.")
    if not field:
        return
    nilai = minta_field_buku(field, FIELD_BUKU[field])
    if not nilai:
        return
    print(f"Yakin ingin mengubah {field} {daftar_buku[idbuku][field]} menjadi {nilai}?")
    ubah = konfirmasi()
    if not ubah:
        return
    daftar_buku[idbuku][field] = nilai
    print(f"{field} berhasil diubah!")

def hapus_buku():
    idbuku = pilih_buku(daftar_buku)
    if not idbuku:
        return
    print(f"Yakin ingin menghapus {daftar_buku[idbuku]['judul']}?")
    hapus = konfirmasi()
    if not hapus:
        return
    print(f"{daftar_buku[idbuku]['judul']} berhasil dihapus!")
    del daftar_buku[idbuku]

    pass