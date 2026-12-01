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
        'genre': 'Fantasi',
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
        'genre': 'Fantasi',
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
        'genre': 'Fantasi',
        'target_usia': 'Remaja',
        'kata_kunci': ['Manga', 'Samurai', 'Alien'],
        'diskon_universal' : ['D002', 'D003'],
        'harga' : 20000,
        'tersedia' : True
    },
    'B004' : {
        'judul' : 'Witch Hat Atelier, Volume 1',
        'pengarang' : 'Kamome Shirahama',
        'tahun_terbit' : 2018,
        'penerbit' : 'Elex Media Komputindo',
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Fantasi',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Manga', 'Sihir'],
        'diskon_universal' : ['D003'],
        'harga' : 18000,
        'tersedia' : True
    },
        'B005' : {
        'judul' : 'Chainsaw Man, Volume 1',
        'pengarang' : 'Tatsuki Fujimoto',
        'tahun_terbit' : 2023,  
        'penerbit' : 'm&c!',
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Fantasi',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Manga', 'Iblis', 'Aksi'],
        'diskon_universal' : [],
        'harga' : 30000,
        'tersedia' : True
    },
    'B006' : {
        'judul' : 'Chainsaw Man, Volume 8',
        'pengarang' : 'Tatsuki Fujimoto',
        'tahun_terbit' : 2024, 
        'penerbit' : 'm&c!', 
        'bahasa' : 'Indonesia',
        'seri' : 8,
        'genre' : 'Fantasi',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Manga', 'Iblis', 'Aksi'],
        'diskon_universal' : [],
        'harga' : 30000,
        'tersedia' : True
    },
    'B007' : {
        'judul' : 'Mushishi, Volume 5',
        'pengarang' : 'Yuki Urushibara',
        'tahun_terbit' : 2007,
        'penerbit' : 'Del Rey',
        'bahasa' : 'Inggris',
        'seri' : 5,
        'genre' : 'Fantasi',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Manga', 'Supernatural', 'Mushi'],
        'diskon_universal' : [],
        'harga' : 25000,
        'tersedia' : True
    },
    'B008' : {
        'judul' : 'Classroom of the Elite: Year 1, Volume 1',
        'pengarang' : 'Syougo Kinugasa',
        'tahun_terbit' : 2019,
        'penerbit' : 'Seven Seas Entertainment',
        'bahasa' : 'Inggris',
        'seri' : 1,
        'genre' : 'Drama Sekolah',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Novel Ringan', 'Sekolah', 'Psikologis'],
        'diskon_universal' : [],
        'harga' : 85000,
        'tersedia' : True
    },
    'B009' : {
        'judul' : 'Classroom of the Elite: Year 2, Volume 1',
        'pengarang' : 'Syougo Kinugasa',
        'tahun_terbit' : 2022,
        'penerbit' : 'Seven Seas Entertainment',
        'bahasa' : 'Inggris',
        'seri' : 1,
        'genre' : 'Drama Sekolah',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Novel Ringan', 'Sekolah', 'Psikologis'],
        'diskon_universal' : [],
        'harga' : 85000,
        'tersedia' : True
    },
    'B010' : {
        'judul' : 'Bungou Stray Dogs 2: Dazai Osamu dan Periode Hitam',
        'pengarang' : 'Kafka Asagiri',
        'tahun_terbit' : 2023, 
        'penerbit' : 'm&c!', 
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Fantasi',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Novel Ringan', 'Detektif', 'Kekuatan Super'],
        'diskon_universal' : [],
        'harga' : 70000,
        'tersedia' : True
    },
    'B011' : {
        'judul' : 'Bungou Stray Dogs: The Day I Picked Up Dazai, Side A',
        'pengarang' : 'Kafka Asagiri',
        'tahun_terbit' : 2026, 
        'penerbit' : 'Yen Press', 
        'bahasa' : 'Inggris',
        'seri' : 1,
        'genre' : 'Fantasi',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Novel Ringan', 'Detektif', 'Kekuatan Super'],
        'diskon_universal' : [],
        'harga' : 90000,
        'tersedia' : True
    },
    'B012' : {
        'judul' : 'Bungou Stray Dogs: The Day I Picked Up Dazai, Side B',
        'pengarang' : 'Kafka Asagiri',
        'tahun_terbit' : 2026,  
        'penerbit' : 'Yen Press',  
        'bahasa' : 'Inggris',
        'seri' : 2,
        'genre' : 'Fantasi',
        'target_usia' : 'Remaja',
        'kata_kunci' : ['Novel Ringan', 'Detektif', 'Kekuatan Super'],
        'diskon_universal' : [],
        'harga' : 90000,
        'tersedia' : True
    },
    'B013' : {
        'judul' : 'Gagal Menjadi Manusia',
        'pengarang' : 'Osamu Dazai',
        'tahun_terbit' : 2020, 
        'penerbit' : 'Penerbit Mai',
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Sastra',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Novel', 'Sastra Jepang', 'Klasik'],
        'diskon_universal' : [],
        'harga' : 65000,
        'tersedia' : True
    },
    'B014' : {
        'judul' : 'Murder in the Crooked House',
        'pengarang' : 'Soji Shimada',
        'tahun_terbit' : 2020,
        'penerbit' : 'Gramedia Pustaka Utama',  # cek
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Misteri',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Novel', 'Detektif', 'Pembunuhan'],
        'diskon_universal' : [],
        'harga' : 85000,
        'tersedia' : True
    },
    'B015' : {
        'judul' : 'Pembunuhan Zodiak Tokyo',
        'pengarang' : 'Soji Shimada',
        'tahun_terbit' : 2020,  # tahun terbit asli; cek tahun edisi Indonesia
        'penerbit' : 'Gramedia Pustaka Utama',  # cek
        'bahasa' : 'Indonesia',
        'seri' : 1,
        'genre' : 'Misteri',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Novel', 'Detektif', 'Pembunuhan'],
        'diskon_universal' : [],
        'harga' : 85000,
        'tersedia' : True
    },
    'B016' : {
        'judul' : 'The Saga of Tanya the Evil, Volume 1: Deus lo Vult',
        'pengarang' : 'Carlo Zen',
        'tahun_terbit' : 2017,
        'penerbit' : 'Yen Press',
        'bahasa' : 'Inggris',
        'seri' : 1,
        'genre' : 'Fantasi',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Novel Ringan', 'Perang', 'Isekai'],
        'diskon_universal' : [],
        'harga' : 95000,
        'tersedia' : True
    },
    'B017' : {
        'judul' : 'The Saga of Tanya the Evil, Volume 2: Plus Ultra',
        'pengarang' : 'Carlo Zen',
        'tahun_terbit' : 2017,
        'penerbit' : 'Yen Press',
        'bahasa' : 'Inggris',
        'seri' : 2,
        'genre' : 'Fantasi',
        'target_usia' : 'Dewasa',
        'kata_kunci' : ['Novel Ringan', 'Perang', 'Isekai'],
        'diskon_universal' : [],
        'harga' : 95000,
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