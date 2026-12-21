"""
Entry Point Aplikasi: Sistem Manajemen Reservasi Hotel (Kasus 6)
Mata Kuliah: Struktur Data (PIF251315)
Jalankan dengan perintah: python main.py
"""

from src.services.hotel_manager import HotelManager
from src.ui.menu import HotelCLI


def main():
    manager = HotelManager()
    app = HotelCLI(manager)
    app.run()


if __name__ == "__main__":
    main()
