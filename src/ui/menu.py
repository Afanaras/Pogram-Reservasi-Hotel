"""
Modul: HotelCLI (Command Line Interface)
"""

import os

from src.models.room import Room
from src.models.reservation import Transaction
from src.services.hotel_manager import HotelManager
from src.structures.hash_table import HashTable
from src.structures.graph import Graph


class HotelCLI:
    def __init__(self, manager: HotelManager = None):
        self.manager = manager if manager is not None else HotelManager()


    # HELPER INPUT & TAMPILAN

    def _print_header(self, title: str):
        print("\n" + "=" * 66)
        print(f"  {title}")
        print("=" * 66)

    def _pause(self):
        input("\n[Tekan ENTER untuk melanjutkan...]")

    def _input_non_empty(self, prompt: str) -> str:
        while True:
            val = input(prompt).strip()
            if val:
                return val
            print("[!] Input tidak boleh kosong. Silakan coba lagi.")

    def _input_int(self, prompt: str, min_val: int = None) -> int:
        while True:
            raw = input(prompt).strip()
            try:
                num = int(raw)
                if min_val is not None and num < min_val:
                    print(f"[!] Nilai minimal adalah {min_val}.")
                    continue
                return num
            except ValueError:
                print("[!] Masukkan angka bulat yang valid.")

    def _input_float(self, prompt: str, min_val: float = 0.0) -> float:
        while True:
            raw = input(prompt).strip()
            try:
                num = float(raw)
                if num < min_val:
                    print(f"[!] Nilai minimal adalah {min_val}.")
                    continue
                return num
            except ValueError:
                print("[!] Masukkan angka nominal yang valid.")


    # MENU UTAMA

    def run(self):
        while True:
            self._print_header("SISTEM MANAJEMEN RESERVASI HOTEL (KASUS 6)")
            print("1. Manajemen Kamar         [Dynamic Array & BST]")
            print("2. Manajemen Tamu          [Hash Table]")
            print("3. Reservasi & Riwayat     [Linked List]")
            print("4. Antrean Check-in        [Queue - FIFO]")
            print("5. Riwayat Aksi & Undo     [Stack - LIFO]")
            print("6. Peta & Rute Area Hotel  [Graph - BFS & DFS]")
            print("7. Menu Demo Struktur Data [BST, Hash Table, Variasi Graph]")
            print("0. Keluar Program")
            print("-" * 66)

            choice = input("Pilih menu [0-7]: ").strip()
            if choice == "1":
                self._menu_rooms()
            elif choice == "2":
                self._menu_guests()
            elif choice == "3":
                self._menu_reservations()
            elif choice == "4":
                self._menu_checkin_queue()
            elif choice == "5":
                self._menu_undo_stack()
            elif choice == "6":
                self._menu_hotel_map()
            elif choice == "7":
                self._menu_demo_structures()
            elif choice == "0":
                print("\nTerima kasih telah menggunakan Sistem Manajemen Reservasi Hotel.")
                break
            else:
                print("[!] Pilihan tidak valid. Masukkan angka 0 sampai 7.")


    # 1. MANAJEMEN KAMAR (Dynamic Array & BST)

    def _menu_rooms(self):
        while True:
            self._print_header("MANAJEMEN KAMAR (Dynamic Array & BST)")
            print("1. Lihat Semua Kamar (Terurut via BST Inorder)")
            print("2. Lihat Urutan Penyimpanan di Dynamic Array")
            print("3. Tambah Kamar Baru")
            print("4. Cari Kamar berdasarkan ID (BST Search)")
            print("5. Ubah Status Kamar (Tercatat ke Undo Stack)")
            print("6. Hapus Kamar (BST & Dynamic Array Delete)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-6]: ").strip()
            if choice == "1":
                rooms = self.manager.get_all_rooms_sorted()
                print(f"\nTotal Kamar: {len(rooms)}")
                for room in rooms:
                    print(f" - {room}")
                self._pause()
            elif choice == "2":
                arr = self.manager.rooms_array
                print(f"\nIsi Dynamic Array (Terisi: {arr.size()} / Kapasitas: {arr.capacity}):")
                for i in range(arr.size()):
                    print(f" Index [{i}] -> {arr.get(i)}")
                self._pause()
            elif choice == "3":
                room_id = self._input_int("Masukkan ID Kamar (contoh 103): ", min_val=1)
                room_type = self._input_non_empty("Tipe Kamar (Standard/Deluxe/Suite/Presidential): ")
                price = self._input_float("Harga per malam (Rp): ", min_val=10000)
                if self.manager.add_room(room_id, room_type, price):
                    print(f"[OK] Kamar {room_id} berhasil ditambahkan ke Dynamic Array & BST.")
                else:
                    print(f"[!] Kamar dengan ID {room_id} sudah ada.")
                self._pause()
            elif choice == "4":
                room_id = self._input_int("Masukkan ID Kamar yang dicari: ", min_val=1)
                room = self.manager.find_room(room_id)
                if room:
                    print(f"[DITEMUKAN via BST] {room}")
                else:
                    print(f"[!] Kamar {room_id} tidak ditemukan.")
                self._pause()
            elif choice == "5":
                room_id = self._input_int("Masukkan ID Kamar: ", min_val=1)
                print(f"Pilih Status: 1={Room.STATUS_TERSEDIA}, 2={Room.STATUS_TERISI}, 3={Room.STATUS_MAINTENANCE}")
                st = input("Pilih [1-3]: ").strip()
                status_map = {
                    "1": Room.STATUS_TERSEDIA,
                    "2": Room.STATUS_TERISI,
                    "3": Room.STATUS_MAINTENANCE
                }
                if st not in status_map:
                    print("[!] Pilihan status tidak valid.")
                elif self.manager.update_room_status(room_id, status_map[st]):
                    print(f"[OK] Status Kamar {room_id} diubah menjadi '{status_map[st]}'.")
                else:
                    print(f"[!] Kamar {room_id} tidak ditemukan.")
                self._pause()
            elif choice == "6":
                room_id = self._input_int("Masukkan ID Kamar yang akan dihapus: ", min_val=1)
                if self.manager.delete_room(room_id):
                    print(f"[OK] Kamar {room_id} berhasil dihapus dari BST dan Dynamic Array.")
                else:
                    print(f"[!] Gagal menghapus. Kamar tidak ditemukan atau sedang berstatus '{Room.STATUS_TERISI}'.")
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 2. MANAJEMEN TAMU (Hash Table)

    def _menu_guests(self):
        while True:
            self._print_header("MANAJEMEN TAMU (Hash Table Mandiri)")
            print("1. Lihat Semua Tamu Terdaftar")
            print("2. Registrasi Tamu Baru")
            print("3. Cari Tamu berdasarkan ID (Hash Table Search)")
            print("4. Hapus Data Tamu (Hash Table Delete)")
            print("5. Lihat Peta Bucket & Load Factor Hash Table")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-5]: ").strip()
            if choice == "1":
                guests = self.manager.get_all_guests()
                print(f"\nTotal Tamu Terdaftar: {len(guests)}")
                for g in guests:
                    print(f" - {g}")
                self._pause()
            elif choice == "2":
                guest_id = self._input_non_empty("Masukkan ID Tamu (contoh TM006): ").upper()
                name = self._input_non_empty("Masukkan Nama Tamu (data simulasi): ")
                contact = self._input_non_empty("Masukkan Kontak Simulasi: ")
                if self.manager.register_guest(guest_id, name, contact):
                    print(f"[OK] Tamu {guest_id} ({name}) berhasil disimpan ke Hash Table.")
                else:
                    print(f"[!] ID Tamu '{guest_id}' sudah terdaftar.")
                self._pause()
            elif choice == "3":
                guest_id = self._input_non_empty("Masukkan ID Tamu yang dicari: ").upper()
                guest = self.manager.find_guest(guest_id)
                if guest:
                    print(f"[DITEMUKAN via Hash Table] {guest}")
                else:
                    print(f"[!] Tamu dengan ID '{guest_id}' tidak ditemukan.")
                self._pause()
            elif choice == "4":
                guest_id = self._input_non_empty("Masukkan ID Tamu yang akan dihapus: ").upper()
                if self.manager.delete_guest(guest_id):
                    print(f"[OK] Tamu '{guest_id}' berhasil dihapus dari Hash Table.")
                else:
                    print(f"[!] Tamu '{guest_id}' tidak ditemukan.")
                self._pause()
            elif choice == "5":
                self.manager.guests_table.display_table()
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 3. RESERVASI & RIWAYAT (Linked List)

    def _menu_reservations(self):
        while True:
            self._print_header("RESERVASI & RIWAYAT TRANSAKSI (Linked List)")
            print("1. Lihat Seluruh Riwayat Reservasi (Linked List Traversal)")
            print("2. Buat Reservasi Baru")
            print("3. Cari Reservasi berdasarkan ID (Linked List Search)")
            print("4. Proses Check-out Tamu")
            print("5. Batalkan Reservasi")
            print("6. Hapus Catatan Riwayat Selesai/Batal (Linked List Delete)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-6]: ").strip()
            if choice == "1":
                print("\n--- RIWAYAT RESERVASI (LINKED LIST) ---")
                self.manager.reservation_history.traversal()
                self._pause()
            elif choice == "2":
                guest_id = self._input_non_empty("Masukkan ID Tamu (contoh TM003): ").upper()
                room_id = self._input_int("Masukkan ID Kamar (contoh 102): ", min_val=1)
                cin = self._input_non_empty("Tanggal Check-in (YYYY-MM-DD): ")
                cout = self._input_non_empty("Tanggal Check-out (YYYY-MM-DD): ")
                print(f"Status Bayar: 1={Transaction.STATUS_LUNAS}, 2={Transaction.STATUS_PENDING}")
                pay_choice = input("Pilih [1-2]: ").strip()
                pay_status = Transaction.STATUS_PENDING if pay_choice == "2" else Transaction.STATUS_LUNAS
                try:
                    res = self.manager.create_reservation(guest_id, room_id, cin, cout, pay_status)
                    print(f"[OK] Reservasi berhasil dibuat:\n     {res}")
                except ValueError as err:
                    print(f"[!] Gagal membuat reservasi: {err}")
                self._pause()
            elif choice == "3":
                res_id = self._input_non_empty("Masukkan ID Reservasi (contoh RSV001): ").upper()
                res = self.manager.find_reservation(res_id)
                if res:
                    print(f"[DITEMUKAN via Linked List] {res}")
                else:
                    print(f"[!] Reservasi '{res_id}' tidak ditemukan.")
                self._pause()
            elif choice == "4":
                res_id = self._input_non_empty("Masukkan ID Reservasi untuk Check-out: ").upper()
                if self.manager.checkout_reservation(res_id):
                    print(f"[OK] Check-out '{res_id}' berhasil. Kamar kembali tersedia.")
                else:
                    print(f"[!] Gagal check-out. Pastikan ID valid dan berstatus 'Check-in'.")
                self._pause()
            elif choice == "5":
                res_id = self._input_non_empty("Masukkan ID Reservasi yang akan dibatalkan: ").upper()
                if self.manager.cancel_reservation(res_id):
                    print(f"[OK] Reservasi '{res_id}' dibatalkan dan kamar dikosongkan.")
                else:
                    print(f"[!] Gagal membatalkan. ID tidak ditemukan atau sudah dibatalkan.")
                self._pause()
            elif choice == "6":
                res_id = self._input_non_empty("Masukkan ID Reservasi yang akan dihapus dari riwayat: ").upper()
                if self.manager.delete_reservation_history(res_id):
                    print(f"[OK] Riwayat '{res_id}' dihapus dari Linked List.")
                else:
                    print("[!] Gagal menghapus. Hanya riwayat berstatus Selesai/Dibatalkan yang boleh dihapus.")
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 4. ANTREAN CHECK-IN (Queue FIFO)

    def _menu_checkin_queue(self):
        while True:
            self._print_header("ANTREAN CHECK-IN RESEPSIONIS (Queue - FIFO)")
            print("1. Lihat Antrean Check-in Saat Ini")
            print("2. Masukkan Reservasi ke Antrean (Enqueue)")
            print("3. Proses Check-in Tamu Terdepan (Dequeue)")
            print("4. Intip Tamu Terdepan (Peek)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-4]: ").strip()
            if choice == "1":
                print()
                self.manager.checkin_queue.display()
                self._pause()
            elif choice == "2":
                res_id = self._input_non_empty("Masukkan ID Reservasi berstatus Booking: ").upper()
                if self.manager.enqueue_checkin(res_id):
                    print(f"[OK] Reservasi '{res_id}' masuk ke antrean check-in.")
                else:
                    print("[!] Gagal masuk antrean. Pastikan ID ada, berstatus Booking, dan belum antre.")
                self._pause()
            elif choice == "3":
                res = self.manager.process_next_checkin()
                if res:
                    print(f"[OK] Tamu berhasil Check-in (FIFO):\n     {res}")
                else:
                    print("[!] Antrean check-in kosong.")
                self._pause()
            elif choice == "4":
                front = self.manager.checkin_queue.peek()
                if front:
                    print(f"[PEEK] Giliran terdepan saat ini: {front}")
                else:
                    print("[!] Antrean sedang kosong.")
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 5. RIWAYAT AKSI & UNDO (Stack LIFO)

    def _menu_undo_stack(self):
        while True:
            self._print_header("RIWAYAT AKSI & UNDO SIMULASI (Stack - LIFO)")
            print("1. Lihat Tumpukan Riwayat Aksi (Display Stack)")
            print("2. Intip Aksi Terakhir (Peek)")
            print("3. Batalkan Aksi Terakhir / UNDO (Pop)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-3]: ").strip()
            if choice == "1":
                print()
                if self.manager.undo_stack.is_empty():
                    print("[Stack Undo Kosong]")
                else:
                    print("--- TOP (Aksi Paling Baru) ---")
                    curr = self.manager.undo_stack.top
                    while curr:
                        print(f"| [{curr.data['action']}] {curr.data['description']}")
                        curr = curr.next
                    print("--- BOTTOM ---")
                self._pause()
            elif choice == "2":
                top_action = self.manager.undo_stack.peek()
                if top_action:
                    print(f"[PEEK] Aksi terakhir: {top_action['description']}")
                else:
                    print("[!] Belum ada aksi yang tercatat di Stack.")
                self._pause()
            elif choice == "3":
                undone = self.manager.undo_last_action()
                if undone:
                    print(f"[OK - UNDO BERHASIL] Membatalkan: {undone['description']}")
                else:
                    print("[!] Tidak ada aksi yang bisa di-undo (Stack kosong).")
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 6. PETA AREA HOTEL (Graph Adjacency List, BFS & DFS)

    def _menu_hotel_map(self):
        while True:
            self._print_header("PETA KETERHUBUNGAN AREA HOTEL (Graph)")
            print("1. Tampilkan Adjacency List Peta Hotel")
            print("2. Tambah Koneksi / Jalur Area Baru")
            print("3. Penelusuran BFS (Breadth-First Search)")
            print("4. Penelusuran DFS (Depth-First Search)")
            print("5. Cari Rute Perjalanan Antar Area (BFS Path)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih aksi [0-5]: ").strip()
            if choice == "1":
                self.manager.hotel_map.display_adjacency_list()
                self._pause()
            elif choice == "2":
                area_a = self._input_non_empty("Nama Area Asal: ")
                area_b = self._input_non_empty("Nama Area Tujuan: ")
                dist = self._input_int("Jarak antar area (meter): ", min_val=1)
                self.manager.add_area_connection(area_a, area_b, dist)
                print(f"[OK] Jalur '{area_a}' <-> '{area_b}' ({dist}m) ditambahkan ke Graph.")
                self._pause()
            elif choice == "3":
                start = self._input_non_empty("Masukkan simpul awal (default: Lobby Resepsionis): ")
                order = self.manager.hotel_map.bfs(start)
                if order:
                    print(f"\n[HASIL BFS dari '{start}']:")
                    print(" -> ".join(order))
                else:
                    print(f"[!] Area '{start}' tidak ditemukan di peta.")
                self._pause()
            elif choice == "4":
                start = self._input_non_empty("Masukkan simpul awal (default: Lobby Resepsionis): ")
                order = self.manager.hotel_map.dfs(start)
                if order:
                    print(f"\n[HASIL DFS dari '{start}']:")
                    print(" -> ".join(order))
                else:
                    print(f"[!] Area '{start}' tidak ditemukan di peta.")
                self._pause()
            elif choice == "5":
                start = self._input_non_empty("Area Asal (contoh Lobby Resepsionis): ")
                dest = self._input_non_empty("Area Tujuan (contoh Spa & Sauna): ")
                result = self.manager.hotel_map.find_route(start, dest)
                if result:
                    path, distance = result
                    print(f"\n[RUTE DITEMUKAN]")
                    print(f"Jalur : {' -> '.join(path)}")
                    print(f"Jarak : {distance} meter")
                else:
                    print("[!] Rute tidak ditemukan. Periksa ejaan nama area di Adjacency List.")
                self._pause()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")


    # 7. MENU DEMONSTRASI TEKNIS STRUKTUR DATA (UNTUK PRESENTASI DOSEN)

    def _menu_demo_structures(self):
        while True:
            self._print_header("MENU DEMONSTRASI TEKNIS STRUKTUR DATA")
            print("1. Demo BST: Visualisasi Bentuk Pohon & 3 Traversal (Pre/In/Post)")
            print("2. Demo Hash Table: Collision, Load Factor, & Auto-Resizing")
            print("3. Demo Variasi Graph: Berarah vs Tidak Berarah, Berbobot vs Tidak")
            print("4. Muat Dataset Simulasi 100 Record (data/sample_100.json)")
            print("0. Kembali ke Menu Utama")

            choice = input("Pilih demo [0-4]: ").strip()
            if choice == "1":
                self._demo_bst()
            elif choice == "2":
                self._demo_hash_table()
            elif choice == "3":
                self._demo_graph_variants()
            elif choice == "4":
                self._load_sample_dataset()
            elif choice == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")

    def _load_sample_dataset(self):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
        json_path = os.path.join(base_dir, "data", "sample_100.json")
        if not os.path.exists(json_path):
            print("[!] File data/sample_100.json belum ada. Jalankan 'python benchmark/generate_data.py' terlebih dahulu.")
            self._pause()
            return
        counts = self.manager.load_dataset_from_json(json_path)
        print("\n[OK] Dataset simulasi 100 record berhasil dimuat ke sistem:")
        print(f" - Kamar (DynamicArray & BST)   : {counts['rooms']}")
        print(f" - Tamu (HashTable)             : {counts['guests']}")
        print(f" - Reservasi (LinkedList)       : {counts['reservations']}")
        print(f" - Area Hotel (DynamicArray)    : {counts['areas']}")
        self._pause()

    def _demo_bst(self):
        self._print_header("DEMO BST: BENTUK POHON & 3 TRAVERSAL")
        bst = self.manager.rooms_bst
        bst.display_tree()

        preorder_keys = [k for k, _ in bst.preorder()]
        inorder_keys = [k for k, _ in bst.inorder()]
        postorder_keys = [k for k, _ in bst.postorder()]

        print(f"\nPreorder  (Root - L - R) : {preorder_keys}")
        print(f"Inorder   (L - Root - R) : {inorder_keys}")
        print(f"Postorder (L - R - Root) : {postorder_keys}")
        print("\nCatatan Analisis:")
        print("- Inorder menghasilkan ID Kamar terurut menaik (ascending).")
        print("- Karena ID 205 dimasukkan pertama, cabang kiri (101-201) dan kanan (210-401) lebih seimbang (balanced).")
        print("- Jika kamar dimasukkan urut menaik (101, 102, 105...), pohon menjadi miring kanan (skewed) dan pencarian mendekati O(n).")
        self._pause()

    def _demo_hash_table(self):
        self._print_header("DEMO HASH TABLE: COLLISION, LOAD FACTOR & RESIZING")
        demo_ht = HashTable(initial_capacity=4, load_factor_threshold=0.75)

        print("1) Kondisi Awal: Kapasitas (m) = 4, Ambang Load Factor = 0.75")
        demo_ht.insert("TM001", "Budi Santoso")
        demo_ht.insert("TM002", "Siti Aminah")
        demo_ht.insert("TM003", "Ahmad Fauzi")
        demo_ht.display_table()

        print("\n2) Menambahkan 'TM004' (n=4 -> 4/4 = 1.00 > 0.75 -> Memicu RESIZING ke m=8):")
        demo_ht.insert("TM004", "Dewi Lestari")
        demo_ht.display_table()

        print("\n3) Menambahkan 'TM010' dan 'TM018' untuk mendemonstrasikan COLLISION:")
        print(f"   Hash('TM010') = {demo_ht._hash_function('TM010')}")
        print(f"   Hash('TM018') = {demo_ht._hash_function('TM018')}")
        demo_ht.insert("TM010", "Eko Prasetyo")
        demo_ht.insert("TM018", "Fitri Handayani")
        demo_ht.display_table()

        collisions = demo_ht.get_collision_info()
        if collisions:
            for idx, keys in collisions:
                print(f"[INFO COLLISION] Bucket [{idx}] menampung lebih dari 1 key: {keys}")
                print("Penanganan: Separate Chaining (Linked Node per bucket).")
        self._pause()

    def _demo_graph_variants(self):
        self._print_header("DEMO VARIASI GRAPH PADA DOMAIN HOTEL")

        print("A. Graph Utama (Tidak Berarah & Berbobot):")
        print("   Alasan: Koridor hotel bisa dilalui bolak-balik (undirected) dan memiliki jarak meter (weighted).")
        self.manager.hotel_map.display_adjacency_list()

        print("\nB. Contoh Variasi 1: Graph BERARAH & TIDAK BERBOBOT (Alur Check-in / Lift Darurat Satu Arah):")
        directed_unweighted = Graph(is_directed=True, is_weighted=False)
        directed_unweighted.add_edge("Pintu Masuk", "Meja Resepsionis")
        directed_unweighted.add_edge("Meja Resepsionis", "Lift Tamu")
        directed_unweighted.add_edge("Lift Tamu", "Koridor Kamar")
        directed_unweighted.display_adjacency_list()
        print("   BFS dari 'Pintu Masuk':", " -> ".join(directed_unweighted.bfs("Pintu Masuk")))

        print("\nC. Contoh Variasi 2: Graph BERARAH & BERBOBOT (Jalur Antar-Lantai dengan Waktu Tempuh):")
        directed_weighted = Graph(is_directed=True, is_weighted=True)
        directed_weighted.add_edge("Lobby Lt 1", "Kamar Lt 2", weight=20)
        directed_weighted.add_edge("Kamar Lt 2", "Rooftop Lt 5", weight=35)
        directed_weighted.add_edge("Rooftop Lt 5", "Lobby Lt 1", weight=45)
        directed_weighted.display_adjacency_list()
        print("   DFS dari 'Lobby Lt 1':", " -> ".join(directed_weighted.dfs("Lobby Lt 1")))
        self._pause()
