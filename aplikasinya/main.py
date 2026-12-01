"""main.py - Titik masuk program Toko Buku."""

import auth
import admin
import user
from data import sesi
from utils import clear_terminal

def jalankan_menu():
    """Membuka menu sesuai role akun yang sedang login."""
    if sesi["role"] == "admin":
        admin.menu_admin()
    else:
        user.menu_user()


def main():
    print("Selamat datang di Toko Buku!")
    # Selama user berhasil login, tampilkan menunya.
    # Setelah logout, kembali ke menu awal agar akun lain bisa masuk.
    while auth.register():
        jalankan_menu()
        sesi["username"] = None  # logout
        sesi["role"] = None
        sesi["data"] = None
    print("Terima kasih, sampai jumpa!")


if __name__ == "__main__":
    clear_terminal()
    main()
