"""auth.py - Autentikasi: register (menu awal), login, sign_up (flowchart Pg. 1-2)."""

import inquirer

from data import sesi, daftar_user, daftar_diskon
from utils import clear_terminal

MIN_USERNAME = 3
MIN_PASSWORD = 6
DISKON_PENGGUNA_BARU = 'D001'  # diskon otomatis untuk akun baru. Isi None untuk mematikan.


def minta_password(msg):
    """Minta password lewat inquirer (tersembunyi). Return None bila kosong/dibatalkan."""
    jawaban = inquirer.prompt([inquirer.Password(name='password', message=msg)])
    if not jawaban or not jawaban['password']:
        return None
    return jawaban['password']

def register():
    """Menu awal (pilih cara login).

    Return True  -> login berhasil, sesi sudah terisi (main.py lanjut ke menu).
    Return False -> pengguna memilih keluar dari program.
    """
    while True:
        clear_terminal(1.5, "Membersihkan terminal...")
        print("Selamat datang di Toko Buku Tofu!")
        pertanyaan = [
            inquirer.List(
                name='pilih_cara',
                message='Pilih cara login',
                choices=[('Login', 'login'), ('Sign Up', 'sign_up'), ('Keluar', 'keluar')]
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if not jawaban or jawaban['pilih_cara'] == 'keluar':
            return False

        cara = jawaban['pilih_cara']
        if cara == 'login':
            if login():
                return True
        elif cara == 'sign_up':
            sign_up()
        else:
            print("Cara login tidak ditemukan!")

def login():
    """Minta username & password. Return True bila berhasil, False bila dibatalkan."""
    print("\n=== LOGIN === (kosongkan username untuk batal)")
    while True:
        username = input("Masukkan username\n> ").strip()
        if not username:
            print("Login dibatalkan.")
            return False
        if username not in daftar_user:
            print("Username tidak ditemukan!")
            continue

        password = minta_password("Masukkan password (kosongkan untuk batal)")
        if password is None:
            print("Login dibatalkan.")
            return False
        if password != daftar_user[username]['password']:
            print("Password salah!")
            continue

        # sesi['data'] menunjuk dict yang SAMA dengan daftar_user[username],
        # jadi perubahan saldo/keranjang langsung tersimpan di daftar_user.
        sesi['username'] = username
        sesi['role'] = daftar_user[username]['role']
        sesi['data'] = daftar_user[username]
        clear_terminal(1, f"Login berhasil! Selamat datang, {username}.")
        return True

def sign_up():
    """Buat akun pengguna baru. Return True bila akun dibuat, False bila dibatalkan."""
    print("\n=== SIGN UP === (kosongkan isian untuk batal)")

    while True:
        username = input("Masukkan username\n> ").strip()
        if not username:
            print("Sign up dibatalkan.")
            return False
        if username.lower() in (nama.lower() for nama in daftar_user):
            print("Username telah dipakai!")
            continue
        if len(username) < MIN_USERNAME or ' ' in username:
            print(f"Username minimal {MIN_USERNAME} karakter dan tanpa spasi!")
            continue
        break

    while True:
        password = minta_password("Masukkan password (kosongkan untuk batal)")
        if password is None:
            print("Sign up dibatalkan.")
            return False
        if len(password) < MIN_PASSWORD:
            print(f"Password minimal {MIN_PASSWORD} karakter!")
            continue
        if minta_password("Ulangi password") != password:
            print("Password tidak sama!")
            continue
        break

    daftar_user[username] = {
        'role': 'pengguna',
        'password': password,
        'saldo': 0,
        'membership': {'aktif': False, 'total_hari': 0, 'total_belanja': 0},
        'diskon_aktif': [DISKON_PENGGUNA_BARU] if DISKON_PENGGUNA_BARU in daftar_diskon else None,
        'keranjang': []
    }
    clear_terminal(1, "Akun berhasil dibuat! Silakan login.")
    return True