import inquirer
from datetime import datetime
from data import sesi, daftar_user, daftar_buku, daftar_diskon, riwayat_transaksi
from template import TABEL_KERANJANG
from utils import clear_terminal, konfirmasi, jadikan_rupiah, tampilkan_tabel

#(blok tes login usertofu1 dihapus. sesi sekarang diisi oleh login di auth.py)

KEMBALI = 'KEMBALI' #nilai pilihan "Kembali". idbuku berbentuk 'B001' jadi tidak akan bentrok

def tampilkan_keranjang(sesi):
    if not sesi['data']['keranjang']:
        print("Keranjang masih kosong!")
        return
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_KERANJANG)

def tambah_keranjang(sesi, daftar):
    if sesi['data']['keranjang'] is None: #akun lama bisa saja berisi None
        sesi['data']['keranjang'] = []
    keranjang = sesi['data']['keranjang']

    #pilihan berbentuk (teks yg tampil, nilai yg dikembalikan) -> jawaban langsung berisi idbuku
    #buku yg sudah terjual (tersedia False) tidak bisa ditambah ke keranjang
    pilihan_buku = [
        (isi['identitas']['judul'], idbuku)
        for idbuku, isi in daftar.items()
        if idbuku not in keranjang and isi['tersedia']
    ]
    if not pilihan_buku:
        print("Tidak ada buku yang bisa ditambahkan ke keranjang!")
        return

    pertanyaan = [
        inquirer.List(
            name = 'pilih_buku',
            message = 'Pilih buku untuk ditambah ke keranjang',
            choices = pilihan_buku + [('Kembali', KEMBALI)]
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    if not jawaban or jawaban['pilih_buku'] == KEMBALI: #cek None dulu sebelum membuka isinya
        return
    idbuku = jawaban['pilih_buku']
    keranjang.append(idbuku)
    print(f"\nBuku {daftar[idbuku]['identitas']['judul']} telah masuk ke keranjang!")

def hapus_keranjang(sesi):
    keranjang = sesi['data']['keranjang']
    if not keranjang:
        print("Keranjang masih kosong!")
        return

    pertanyaan = [
        inquirer.List(
            name = 'pilih_buku',
            message = 'Pilih buku untuk dihapus',
            choices = [(daftar_buku[idbuku]['identitas']['judul'], idbuku) for idbuku in keranjang] + [('Kembali', KEMBALI)]
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    if not jawaban or jawaban['pilih_buku'] == KEMBALI:
        return
    idbuku = jawaban['pilih_buku']
    keranjang.remove(idbuku)
    print(f"\nBuku {daftar_buku[idbuku]['identitas']['judul']} dihapus dari keranjang!")

def pembayaran(sesi):
    data_user = sesi['data']
    keranjang = data_user['keranjang'] or []
    harga_kotor, jumlah_item = hitung_diskon(sesi, diskon_dipakai=False)

    if jumlah_item == 0:
        print("Tidak ada buku yang bisa dibayar! Keranjang kosong atau bukunya sudah terjual.")
        return

    #buku yg sudah terjual dilewati saat bayar, tapi tetap di keranjang (kayak shopee)
    for idbuku in keranjang:
        if not daftar_buku[idbuku]['tersedia']:
            print(f"Dilewati (sudah terjual): {daftar_buku[idbuku]['identitas']['judul']}")

    print(f"""
Memproses {jumlah_item} item.
Total harga {jadikan_rupiah(harga_kotor)}!
""")
    diskon_dipakai = []
    if data_user['diskon_aktif']:
        print("Anda memiliki diskon di tas anda!")
        pertanyaan = [
            inquirer.Checkbox(
                name = 'pilih_diskon',
                message = 'Pakai diskon (spasi untuk memilih, enter untuk lanjut)',
                choices = [(daftar_diskon[iddiskon]['nama_diskon'], iddiskon) for iddiskon in data_user['diskon_aktif']]
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if not jawaban: #Ctrl+C = batalkan pembayaran
            return
        diskon_dipakai = jawaban['pilih_diskon'] #list idDiskon. kosong = tidak pakai diskon
    else:
        print("Tidak ada diskon di dalam tas.")

    harga_bersih, jumlah_item = hitung_diskon(sesi, diskon_dipakai)
    print(f"""
Memproses {jumlah_item} item.
Total harga {jadikan_rupiah(harga_bersih)}!
Saldo anda {jadikan_rupiah(data_user['saldo'])}.
""")
    if data_user['saldo'] < harga_bersih:
        print(f"Saldo tidak cukup! Kurang {jadikan_rupiah(harga_bersih - data_user['saldo'])}.")
        return
    if not konfirmasi("Lanjutkan pembayaran?"): #konfirmasi mengembalikan None kalau 'Tidak'
        return

    #pembayaran berhasil, baru data diubah
    dibeli = [idbuku for idbuku in keranjang if daftar_buku[idbuku]['tersedia']]
    data_user['saldo'] -= harga_bersih
    for idbuku in dibeli:
        daftar_buku[idbuku]['tersedia'] = False #user lain tidak bisa membayar buku ini lagi
        keranjang.remove(idbuku)
    for iddiskon in diskon_dipakai:
        data_user['diskon_aktif'].remove(iddiskon) #diskon sekali pakai
    data_user['membership']['total_belanja'] = (data_user['membership']['total_belanja'] or 0) + 1 #+1 per transaksi
    riwayat_transaksi.append({
        'username' : sesi['username'],
        'waktu' : datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'buku' : dibeli,
        'diskon_dipakai' : diskon_dipakai,
        'total' : harga_bersih
    })
    print("Pembayaran berhasil!")

def hitung_diskon(sesi, diskon_dipakai):
    #diskon bertumpuk dikalikan berurutan: harga x (1 - nilai1) x (1 - nilai2) ...
    harga_total = 0
    jumlah_item = 0
    for idbuku in sesi['data']['keranjang'] or []:
        if daftar_buku[idbuku]['tersedia']:
            harga_terdiskon = daftar_buku[idbuku]['harga']
            for diskon in daftar_buku[idbuku]['diskon_universal'] or []: #bisa None
                harga_terdiskon *= 1 - daftar_diskon[diskon]['nilai']
            harga_total += harga_terdiskon
            jumlah_item += 1

    for diskon in diskon_dipakai or []: #False/None/[] = tidak pakai diskon
        harga_total *= 1 - daftar_diskon[diskon]['nilai']

    return int(round(harga_total)), jumlah_item #dibulatkan ke rupiah utuh

def tambah_saldo():
    pass

def gabung_membership():
    pass

def tampilkan_buku():
    pass

def tambah_buku():
    pass

def edit_buku():
    pass

def hapus_buku():
    pass

def tampilkan_diskon():
    pass

def tambah_diskon():
    pass

def edit_diskon():
    pass

def hapus_diskon():
    pass