from data import daftar_buku, daftar_diskon
from utils import jadikan_rupiah

TABEL_BUKU = [
    ("Judul", lambda key, value: value['judul']), #lambda key, value: mengembalikan
    ("Pengarang", lambda key, value: value['pengarang']), #apapun setelah ":"
    ("Harga", lambda key, value: jadikan_rupiah(value['harga'])),
    ("Diskon", lambda key, value: "; ".join(daftar_diskon[diskon]['nama_diskon'] for diskon in value['diskon_universal'] or [] if diskon in daftar_diskon) or "-"),
    ("Tersedia?", lambda key, value: '✅' if value['tersedia'] else '❌')
]

TABEL_DETAIL_BUKU = TABEL_BUKU[:2] + [
    ("Tahun Terbit", lambda key, value: value['tahun_terbit']),
    ("Penerbit", lambda key, value: value['penerbit']),
    ("Bahasa", lambda key, value: value['bahasa']),
    ("Seri", lambda key, value: value['seri']),
    ("Genre", lambda key, value: value['genre']),
    ("Target Usia", lambda key, value: value['target_usia']),
    ("Kata Kunci", lambda key, value: ", ".join(value['kata_kunci']))
] + TABEL_BUKU[2:4]

TABEL_KERANJANG = [
    ("Nama Pengguna", lambda key, value: key),
    ("Keranjang", lambda key, value: "; ".join(daftar_buku[idbuku]['judul'] for idbuku in value['keranjang'] or [] if idbuku in daftar_buku) or "-") #isi keranjang adalah idbuku
]

TABEL_MEMBERSHIP = [
    ("Nama Pengguna", lambda key, value: key),
    ("Status Aktivasi", lambda key, value: 'Aktif' if value['membership']['aktif'] else 'Belum aktif'),
    ("Total Hari", lambda key, value: value['membership']['total_hari'] or 0),
    ("Total Belanja", lambda key, value: jadikan_rupiah(value['membership']['total_belanja'] or 0))
]

TABEL_DISKON = [
    ("ID", lambda key, value: key),
    ("Nama Diskon", lambda key, value: value['nama_diskon']),
    ("Potongan", lambda key, value: f"{value['nilai'] * 100:g}%")
]

FIELD_BUKU = {
    'judul': 'judul',
    'pengarang': 'pengarang',
    'tahun_terbit': 'tahun terbit',
    'penerbit': 'penerbit',
    'bahasa': 'bahasa',
    'seri': 'seri',
    'genre': 'genre',
    'target_usia': 'target usia',
    'kata_kunci': 'kata kunci',
    'diskon_universal': 'diskon universal',
    'harga': 'harga',
    'tersedia': 'ketersediaan'
}

TABEL_TRANSAKSI = [
    ("ID", lambda key, value: value['id']),
    ("Waktu", lambda key, value: value['waktu']),
    ("Pengguna", lambda key, value: value['username']),
    ("Jumlah Item", lambda key, value: len(value['item'])),
    ("Total Bayar", lambda key, value: jadikan_rupiah(value['total_bayar'])),
]

TABEL_LAPORAN_PENGGUNA = [
    ("Pengguna", lambda key, value: key),
    ("Jumlah Transaksi", lambda key, value: value['transaksi']),
    ("Total Belanja", lambda key, value: jadikan_rupiah(value['total'])),
]