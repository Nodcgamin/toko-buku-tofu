import datetime
from data import daftar_buku, daftar_diskon, riwayat_transaksi
from template import TABEL_MEMBERSHIP
from utils import clear_terminal, konfirmasi, jadikan_rupiah, tampilkan_tabel, minta_angka, minta_string, inquirer_promax

def catat_transaksi(sesi, id_buku_dibeli, harga_universal, harga_bersih, kode_dipakai):
    items = [
        {
            'id_buku': idbuku,
            'judul': daftar_buku[idbuku]['judul'],
            'harga': daftar_buku[idbuku]['harga'],
        }
        for idbuku in id_buku_dibeli
    ]

    transaksi = {
        'id': f"TRX-{len(riwayat_transaksi) + 1:04d}",
        'waktu': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'username': sesi['username'],
        'item': items,
        'subtotal': sum(item['harga'] for item in items),
        'harga_universal': harga_universal,
        'diskon_dipakai': [
            {'kode': kode, 'nama': daftar_diskon[kode]['nama_diskon']}
            for kode in kode_dipakai
        ],
        'total_bayar': harga_bersih,
    }
    riwayat_transaksi.append(transaksi)
    return transaksi

def pembayaran(sesi):
    BATAL = "BATAL"
    TIDAK = "TIDAK"
    harga_universal, jumlah_item, x = hitung_diskon(sesi, None)
    if jumlah_item == 0:
        print("Keranjang kosong!")
        return

    print(f"""
Memproses {jumlah_item} item.
Total harga {jadikan_rupiah(harga_universal)}!
""")

    kode_dipakai = []                   
    if sesi['data']['diskon_aktif']:
        print("Anda memiliki diskon di tas anda!")
        pilihan = [(daftar_diskon[kode_diskon]['nama_diskon'], kode_diskon)
                   for kode_diskon in sesi['data']['diskon_aktif']]
        pilihan += [("Tidak Pakai Diskon", TIDAK),
                    ("Batalkan Pembayaran", BATAL)]

        dipilih = inquirer_promax(pilihan, msg="Pilih diskon untuk dipakai.")
        if not dipilih:
            clear_terminal()
            return pembayaran(sesi)
        if dipilih == BATAL:
            clear_terminal(msg="Mengembalikan ke navigasi pengguna...")
            return
        if dipilih != TIDAK:
            kode_dipakai = [dipilih]
    else:
        print("Tidak ada diskon di dalam tas.")

    harga_bersih, jumlah_item, buku_diproses = hitung_diskon(sesi, kode_dipakai)
    print(f"""
Memproses {jumlah_item} item.
Total harga: {jadikan_rupiah(harga_bersih)}!
Saldo anda: {jadikan_rupiah(sesi['data']['saldo'])}
""")

    if sesi['data']['saldo'] < harga_bersih:
        print("Saldo tidak cukup.")
        return

    if not konfirmasi(msg=f"Bayar sebesar {jadikan_rupiah(harga_bersih)}?"):
        clear_terminal()
        return

    id_buku_dibeli = list(buku_diproses)
    catat_transaksi(sesi, id_buku_dibeli, harga_universal, harga_bersih, kode_dipakai)

    sesi['data']['saldo'] -= harga_bersih
    for idbuku in buku_diproses:
        sesi['data']['keranjang'].remove(idbuku)
        daftar_buku[idbuku]['tersedia'] = False
    for kode in kode_dipakai: 
        sesi['data']['diskon_aktif'].remove(kode)
    print("Pembayaran berhasil!")

def hitung_diskon(sesi, diskon_dipakai):
    harga_total = 0
    jumlah_item = 0
    buku_diproses = []

    for idbuku in sesi['data']['keranjang']:
        buku = daftar_buku[idbuku]
        if not buku['tersedia']:
            continue

        harga_terdiskon = buku['harga']
        for kode in buku['diskon_universal']:
            diskon = daftar_diskon.get(kode)
            if diskon:
                harga_terdiskon -= harga_terdiskon * diskon['nilai']

        harga_total += harga_terdiskon
        jumlah_item += 1
        buku_diproses.append(idbuku)

    for kode in diskon_dipakai or []:
        diskon = daftar_diskon.get(kode)
        if diskon:
            harga_total -= harga_total * diskon['nilai']

    return round(harga_total), jumlah_item, buku_diproses

def tambah_saldo(sesi):
    metode_tersedia = ["TofuPay", "TofuPaylater", "BNI", "BRI", "Mandiri", "BCA", "Danamon"]
    metode_terpilih = inquirer_promax(metode_tersedia, msg="Silahkan pilih metode Top Up saldo.")
    if not metode_terpilih:
        print("Mengembalikan...")
        return
    nominal = minta_angka(0, None, "Masukkan nominal tambah saldo atau /k untuk kembali.")
    if nominal == '/k':
        return
    
    TABEL_TOPUP = [
    ("Nama Pengguna", lambda key, value: key),
    ("Metode Bayar", lambda key, value: metode_terpilih),
    ("Nominal", lambda key, value: nominal)
    ]

    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_TOPUP, berhalaman=False)
    lanjutkan = konfirmasi(msg="Lanjutkan Top Up?")
    if lanjutkan:
        sesi['data']['saldo'] += nominal
        print(f"""Terima kasih {sesi['username']} telah Top Up {jadikan_rupiah(nominal)}!
Saldo anda sekarang: {jadikan_rupiah(sesi['data']['saldo'])}        
""")

def membership(sesi):
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_MEMBERSHIP, berhalaman=False)
    if sesi['data']['membership']['aktif']:
        print("Anda sudah bergabung dengan membership!")
        input("Masukkan apa saja untuk kembali.\n> ")
        clear_terminal("Mengembalikan ke menu pengguna...")
    else:
        print("Anda belum bergabung dengan membership!")
        gabung = konfirmasi(msg="Gabung dengan membership sekarang?")
        if not gabung:
            clear_terminal("Mengembalikan ke menu pengguna...")
            return
        sesi['data']['membership']['aktif'] = True
        print(f"{sesi['username']} berhasil bergabung membership!")
    
def tampilkan_diskon():
    pass

def tambah_diskon():
    pass

def edit_diskon():
    pass

def hapus_diskon():
    pass