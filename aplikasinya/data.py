sesi = {'username':None, 'role':None, 'data':None} #simpan dict dg. username sebagai key

daftar_user = {
    'admintofu' : {
        'role' : 'admin',
        'password' : 'admin123',
        'saldo' : 0,
        'membership' : {
            'aktif' : True,
            'total_hari' : 500,
            'total_belanja' : None
        },
        'diskon_aktif' : None,
        'keranjang' : None
    },
    'usertofu1' : {
        'role' : 'pengguna',
        'password' : 'user123',
        'saldo' : 1000000,
        'membership' : {
            'aktif' : True,
            'total_hari' : 100,
            'total_belanja' : 19000 #berupa nominal uang, tetap dihitung meski blm join membership
        },
        'diskon_aktif' : [
            'D001'
        ],
        'keranjang' : [ #buku yg sama bisa masuk keranjang berbeda dalam satu waktu,
            'B001','B002'      #jika user1 membayar buku lebih dahulu, tersedia buku berubah False
        ]               #user 2 tidak bisa bayar bukunya/di-skip di kasir,
    },                  #walau buku tsb. masih ada di keranjang (kayak shopee)
    'usertofu2' : {
        'role' : 'pengguna',
        'password' : 'user234',
        'saldo' : 50000,
        'membership' : {
            'aktif' : False,
            'total_hari' : 100,
            'total_belanja' : 111000000
        },
        'diskon_aktif' : None,
        'keranjang' : [
            'B001'
        ]
    }
}

daftar_buku = {
    'B001': {
        'judul': 'Gintama, Volume 1',
        'pengarang': 'Hideaki Sorachi',
        'tahun_terbit': 2007,
        'penerbit': 'Viz Media',
        'bahasa': 'Inggris',
        'seri': 1,
        'genre': 'Fiksi Fantasi',
        'target_usia': 'Remaja',
        'kata_kunci': ['Manga', 'Samurai', 'Alien'],
        'diskon_universal': [],
        'harga': 20000,
        'tersedia': True
    },
    'B002' : {
        'judul' : 'Gintama, Volume 2',
        'pengarang' : 'Hideaki Sorachi',
        'tahun_terbit' : 2007,
        'penerbit' : 'Viz Media',
        'bahasa' : 'Inggris',
        'seri' : 2,
        'genre': 'Fiksi Fantasi',
        'target_usia': 'Remaja',
        'kata_kunci': ['Manga', 'Samurai', 'Alien'],
        'diskon_universal' : ['D002'],
        'harga' : 20000,
        'tersedia' : True
    },
    'B003' : {
        'judul' : 'Gintama, Volume 3',
        'pengarang' : 'Hideaki Sorachi',
        'tahun_terbit' : 2007,
        'penerbit' : 'Viz Media',
        'bahasa' : 'Inggris',
        'seri' : 3,
        'genre': 'Fiksi Fantasi',
        'target_usia': 'Remaja',
        'kata_kunci': ['Manga', 'Samurai', 'Alien'],
        'diskon_universal' : ['D002', 'D003'],
        'harga' : 20000,
        'tersedia' : True
    }
}

daftar_diskon = {
    'D001' : {
        'nama_diskon' : 'Diskon 50% Pengguna Baru',
        'nilai' : 0.50,
    },
    'D002' : {
        'nama_diskon' : "Diskon 75% Selector's Pick",
        'nilai' : 0.75,
    },
    'D003' : {
        'nama_diskon' : 'Diskon 25%, 26 November',
        'nilai' : 0.25,
    }

}

#diisi oleh pembayaran() di pembayaran.py setiap pembayaran berhasil, dipakai untuk laporan
#bentuk satu transaksi: {'id', 'waktu', 'username', 'item': [{'id_buku','judul','harga'}], 'subtotal',
#'harga_universal', 'diskon_dipakai': [{'kode','nama'}], 'total_bayar'}
riwayat_transaksi = []