import inquirer
from data import sesi, daftar_user, daftar_buku, daftar_diskon
from template import TABEL_KERANJANG
from utils import clear_terminal, konfirmasi, jadikan_rupiah, tampilkan_tabel, minta_angka, inquirer_promax

###untuk tes. hapus setelah selesai
username = 'usertofu1'
sesi['username'] = username
sesi['data'] = daftar_user[sesi['username']]
###

def tampilkan_keranjang(sesi):
    if not sesi['data']['keranjang']:
        print("Keranjang masih kosong!")
        return
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_KERANJANG)

def tambah_keranjang(sesi, daftar):
    pilihan = [isi['identitas']['judul'] for idbuku, isi in daftar.items() if idbuku not in sesi['data']['keranjang']] + ['Kembali']
    jawaban = inquirer_promax(pilihan, msg='Pilih buku untuk ditambah ke keranjang')
    for idbuku in daftar_buku:
        if jawaban == daftar_buku[idbuku]['identitas']['judul']:
            buku = idbuku
    if not jawaban or jawaban == 'Kembali':
        return
    sesi['data']['keranjang'].append(buku)
    print(f"\nBuku {jawaban} telah masuk ke keranjang!")

def hapus_keranjang(sesi):
    pilihan = [daftar_buku[idbuku]['identitas']['judul'] for idbuku in sesi['data']['keranjang'] ] + ['Kembali']
    jawaban = inquirer_promax(pilihan, msg="Pilihan buku untuk dihapus.")
    if not jawaban or jawaban == 'Kembali':
        return
    for idbuku in daftar_buku:
        if jawaban == daftar_buku[idbuku]['identitas']['judul']:
            sesi['data']['keranjang'].remove(idbuku)
            print(f"\nBuku {jawaban['pilih_buku']} dihapus dari keranjang!")

def pembayaran(sesi):
    harga_kotor, jumlah_item = hitung_diskon(sesi, diskon_dipakai=False)
    print(f"""
Memproses {jumlah_item} item.
Total harga {jadikan_rupiah(harga_kotor)}!")
""")
    
    if sesi['data']['diskon_aktif']:
        print("Anda memiliki diskon di tas anda!")
        diskon_tersedia = [daftar_diskon[diskon]['nama_diskon'] for diskon in sesi['data']['diskon_aktif']]
        pilihan = [diskon_tersedia] + ['Tidak Pakai Diskon', 'Batalkan Pembayaran']
        diskon_dipakai = inquirer_promax(pilihan, msg="Pilih diskon untuk dipakai.")
        if not diskon_dipakai:
            clear_terminal()
            pembayaran(sesi)
        elif 'Batalkan Pembayaran':
            clear_terminal(msg="Mengembalikan ke navigasi pengguna...")
        elif diskon_dipakai == 'Tidak Pakai Diskon':
            diskon_dipakai = False
    else:
        print("Tidak ada diskon di dalam tas.")
        diskon_dipakai = False

    harga_bersih, jumlah_item = hitung_diskon(sesi, diskon_dipakai)
    print(f"""
Memproses {jumlah_item} item.
Total harga: {jadikan_rupiah(harga_bersih)}!
Saldo anda: {jadikan_rupiah(sesi['data'['saldo']])}    
""")

    bayar = konfirmasi(msg=f"Bayar sebesar {jadikan_rupiah(harga_bersih)}")
    if not bayar:
        clear_terminal()
        return

def hitung_diskon(sesi, diskon_dipakai):
    harga_total = 0
    jumlah_item = 0
    for idbuku in sesi['data']['keranjang']:
        if daftar_buku[idbuku]['tersedia']:
            harga_terdiskon = daftar_buku[idbuku]['harga']
            for diskon in daftar_buku[idbuku]['diskon_universal']:
                harga_terdiskon += harga_terdiskon - daftar_buku[idbuku]['harga']/daftar_diskon[diskon]['nilai']
            harga_total += harga_terdiskon
            jumlah_item += 1

    if diskon_dipakai:
        for diskon in diskon_dipakai:
            harga_total += harga_total - harga_total/daftar_diskon[diskon]['nilai']

    return harga_total, jumlah_item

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

clear_terminal()
tambah_saldo(sesi)