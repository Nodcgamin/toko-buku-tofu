from datetime import datetime
from data import daftar_buku, daftar_diskon, daftar_user, riwayat_transaksi
from template import TABEL_MEMBERSHIP, TABEL_DISKON, TABEL_TRANSAKSI, TABEL_LAPORAN_PENGGUNA
import inquirer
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
    harga_universal, jumlah_item, _ = hitung_diskon(sesi, None)
    if jumlah_item == 0:
        print("Tidak ada buku yang bisa dibayar (keranjang kosong atau semua sudah terjual)!")
        return

    habis = [daftar_buku[i]['judul'] for i in sesi['data']['keranjang']
             if i in daftar_buku and not daftar_buku[i]['tersedia']]
    if habis:
        print("Dilewati karena sudah terjual: " + "; ".join(habis))

    print(f"""
Memproses {jumlah_item} item.
Total harga {jadikan_rupiah(harga_universal)}!
""")

    kode_dipakai = []
    if sesi['data']['diskon_aktif']:
        print("Anda memiliki diskon di tas anda!")
        pilihan = [(daftar_diskon[kode_diskon]['nama_diskon'], kode_diskon)
                   for kode_diskon in sesi['data']['diskon_aktif'] if kode_diskon in daftar_diskon]
        pilihan += [("Tidak Pakai Diskon", TIDAK),
                    ("Batalkan Pembayaran", BATAL)]

        dipilih = inquirer_promax(pilihan, msg="Pilih diskon untuk dipakai.")
        if not dipilih or dipilih == BATAL:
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

    catat_transaksi(sesi, list(buku_diproses), harga_universal, harga_bersih, kode_dipakai)

    sesi['data']['saldo'] -= harga_bersih
    for idbuku in buku_diproses:
        sesi['data']['keranjang'].remove(idbuku)
        daftar_buku[idbuku]['tersedia'] = False
    for kode in kode_dipakai:
        sesi['data']['diskon_aktif'].remove(kode)
    member = sesi['data']['membership']
    member['total_belanja'] = (member['total_belanja'] or 0) + harga_bersih  # nominal uang
    print("Pembayaran berhasil!")

def hitung_diskon(sesi, diskon_dipakai):
    """Return tuple (total harga, jumlah item, daftar id buku yang diproses)."""
    harga_total = 0
    jumlah_item = 0
    buku_diproses = []

    for idbuku in sesi['data']['keranjang'] or []:
        buku = daftar_buku.get(idbuku)
        if not buku or not buku['tersedia']:
            continue

        harga_terdiskon = buku['harga']
        for kode in buku['diskon_universal'] or []:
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
    nominal = minta_angka(1, None, "Masukkan nominal tambah saldo atau /k untuk kembali.")
    if nominal is None:
        return

    TABEL_TOPUP = [
        ("Nama Pengguna", lambda key, value: key),
        ("Metode Bayar", lambda key, value: metode_terpilih),
        ("Nominal", lambda key, value: jadikan_rupiah(nominal))
    ]

    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_TOPUP, berhalaman=False)
    if konfirmasi(msg="Lanjutkan Top Up?"):
        sesi['data']['saldo'] += nominal
        print(f"""Terima kasih {sesi['username']} telah Top Up {jadikan_rupiah(nominal)}!
Saldo anda sekarang: {jadikan_rupiah(sesi['data']['saldo'])}
""")

def membership(sesi):
    tampilkan_tabel({sesi['username']:sesi['data']}, TABEL_MEMBERSHIP, berhalaman=False)
    if sesi['data']['membership']['aktif']:
        print("Anda sudah bergabung dengan membership!")
        return
    print("Anda belum bergabung dengan membership!")
    if not konfirmasi(msg="Gabung dengan membership sekarang?"):
        return
    sesi['data']['membership']['aktif'] = True
    print(f"{sesi['username']} berhasil bergabung membership!")

def riwayat_pengguna(sesi):
    milik = {t['id']: t for t in riwayat_transaksi if t['username'] == sesi['username']}
    if not milik:
        print("Belum ada transaksi!")
        return
    tampilkan_tabel(milik, TABEL_TRANSAKSI)

# ===== Diskon (admin) =====

def buat_id_diskon():
    if not daftar_diskon:
        return 'D001'
    return f"D{max(int(kode[1:]) for kode in daftar_diskon) + 1:03d}"

def pilih_diskon(msg="Pilih diskon."):
    pilihan = [(f"{isi['nama_diskon']} ({isi['nilai'] * 100:g}%)", kode) for kode, isi in daftar_diskon.items()]
    if not pilihan:
        print("Belum ada diskon!")
        return
    return inquirer_promax(pilihan, msg)

def tampilkan_diskon():
    tampilkan_tabel(daftar_diskon, TABEL_DISKON, berhalaman=False)

def minta_field_diskon(field):
    """Return nilai baru field diskon, None bila dibatalkan."""
    if field == 'nama_diskon':
        return minta_string(maxim=100, msg="Masukkan nama diskon atau /k untuk batal.")
    persen = minta_angka(1, 100, "Masukkan potongan dalam persen (1-100) atau /k untuk batal.")
    return None if persen is None else persen / 100

def tambah_diskon():
    diskon_baru = {}
    for field in ('nama_diskon', 'nilai'):
        nilai = minta_field_diskon(field)
        if nilai is None:
            print("Penambahan diskon dibatalkan!")
            return
        diskon_baru[field] = nilai
    kode = buat_id_diskon()
    tampilkan_tabel({kode: diskon_baru}, TABEL_DISKON, berhalaman=False)
    if not konfirmasi(msg="Data diskon sudah benar?"):
        print("Penambahan diskon dibatalkan!")
        return
    daftar_diskon[kode] = diskon_baru
    print(f"{diskon_baru['nama_diskon']} ditambahkan ({kode})!")

def edit_diskon():
    kode = pilih_diskon("Pilih diskon yang ingin diedit.")
    if not kode:
        return
    field = inquirer_promax([("Nama", 'nama_diskon'), ("Potongan", 'nilai')],
                            msg="Pilih field yang ingin diedit.")
    if not field:
        return
    nilai = minta_field_diskon(field)
    if nilai is None:
        return
    print(f"Yakin ingin mengubah {field} dari {daftar_diskon[kode][field]} menjadi {nilai}?")
    if not konfirmasi():
        return
    daftar_diskon[kode][field] = nilai
    print("Diskon berhasil diubah!")

def hapus_diskon():
    kode = pilih_diskon("Pilih diskon yang ingin dihapus.")
    if not kode:
        return
    print(f"Yakin ingin menghapus {daftar_diskon[kode]['nama_diskon']}?")
    if not konfirmasi():
        return
    nama = daftar_diskon.pop(kode)['nama_diskon']
    for buku in daftar_buku.values():  # bersihkan semua pemakaian diskon ini
        if buku['diskon_universal'] and kode in buku['diskon_universal']:
            buku['diskon_universal'].remove(kode)
    for isi in daftar_user.values():
        if isi['diskon_aktif'] and kode in isi['diskon_aktif']:
            isi['diskon_aktif'].remove(kode)
    print(f"{nama} berhasil dihapus!")

def atur_diskon_buku():
    """Admin: nyalakan/matikan sebuah diskon pada buku-buku tertentu."""
    kode = pilih_diskon("Pilih diskon yang ingin diatur.")
    if not kode:
        return
    diskon = daftar_diskon[kode]
    aktif = [idbuku for idbuku, buku in daftar_buku.items() if kode in (buku['diskon_universal'] or [])]
    print(f"""
Diskon : {diskon['nama_diskon']}
Nilai  : {diskon['nilai'] * 100:g}%
Aktif di {len(aktif)} buku: {'; '.join(daftar_buku[i]['judul'] for i in aktif) or '-'}
""")
    if not daftar_buku:
        print("Belum ada buku!")
        return
    aksi = inquirer_promax([("Pilih buku yang dipasangi diskon", 'atur')], msg="Pilih aksi.")
    if aksi != 'atur':
        print("Dibatalkan, kembali ke menu.")
        return
    jawaban = inquirer.prompt([inquirer.Checkbox(
        name='buku',
        message='Centang buku yang dipasangi diskon (spasi: pilih/batal pilih, Enter: simpan)',
        choices=[(buku['judul'], idbuku) for idbuku, buku in daftar_buku.items()],
        default=aktif
    )])
    if jawaban is None:
        print("Dibatalkan, kembali ke menu.")
        return
    dipilih = jawaban['buku']
    dinyalakan = [i for i in dipilih if i not in aktif]
    dimatikan = [i for i in aktif if i not in dipilih]
    if not dinyalakan and not dimatikan:
        print("Tidak ada perubahan.")
        return
    print("Dinyalakan di: " + ('; '.join(daftar_buku[i]['judul'] for i in dinyalakan) or '-'))
    print("Dimatikan di : " + ('; '.join(daftar_buku[i]['judul'] for i in dimatikan) or '-'))
    if not konfirmasi(msg="Simpan perubahan?"):
        return
    for idbuku in dinyalakan:
        if daftar_buku[idbuku]['diskon_universal'] is None:
            daftar_buku[idbuku]['diskon_universal'] = []
        daftar_buku[idbuku]['diskon_universal'].append(kode)
    for idbuku in dimatikan:
        daftar_buku[idbuku]['diskon_universal'].remove(kode)
    print("Pengaturan diskon tersimpan!")

# ===== Laporan (admin) =====

def laporan_penjualan():
    if not riwayat_transaksi:
        print("Belum ada transaksi!")
        return
    total_pendapatan = sum(t['total_bayar'] for t in riwayat_transaksi)
    total_buku = sum(len(t['item']) for t in riwayat_transaksi)
    pembeli = set(t['username'] for t in riwayat_transaksi)  # set: pembeli unik
    print(f"""=== LAPORAN PENJUALAN ===
Jumlah transaksi : {len(riwayat_transaksi)}
Buku terjual     : {total_buku}
Pembeli unik     : {len(pembeli)}
Total pendapatan : {jadikan_rupiah(total_pendapatan)}
Rata-rata/transaksi: {jadikan_rupiah(total_pendapatan / len(riwayat_transaksi))}
""")
    per_pengguna = {}
    for t in riwayat_transaksi:
        ringkas = per_pengguna.setdefault(t['username'], {'transaksi': 0, 'total': 0})
        ringkas['transaksi'] += 1
        ringkas['total'] += t['total_bayar']
    tampilkan_tabel(per_pengguna, TABEL_LAPORAN_PENGGUNA, berhalaman=False)
    print("\nRiwayat transaksi:")
    tampilkan_tabel({t['id']: t for t in riwayat_transaksi}, TABEL_TRANSAKSI)