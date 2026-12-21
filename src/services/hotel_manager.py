"""
Service: HotelManager
Peran: Pengendali Utama (Business Logic) yang mengintegrasikan seluruh 7 Struktur Data Inti:
  1. DynamicArray       -> Inventaris kamar hotel
  2. BinarySearchTree   -> Indeks pencarian cepat kamar berdasarkan ID Kamar
  3. HashTable          -> Database tamu instan O(1) berdasarkan ID Tamu
  4. Queue              -> Antrean check-in resepsionis (FIFO)
  5. LinkedList         -> Riwayat kronologis reservasi tamu
  6. Stack              -> Riwayat pembatalan/perubahan aksi untuk fitur UNDO (LIFO)
  7. Graph              -> Peta keterhubungan fasilitas/area hotel (BFS & DFS)
"""

import json
import sys
import os

# Menambahkan root project ke sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.structures.dynamic_array import DynamicArray
from src.structures.bst import BinarySearchTree
from src.structures.hash_table import HashTable
from src.structures.queue import Queue
from src.structures.linked_list import LinkedList
from src.structures.stack import Stack
from src.structures.graph import Graph

from src.models.guest import Guest
from src.models.room import Room
from src.models.reservation import Reservation, Transaction
from src.models.area import Area


class HotelManager:
    def __init__(self):
        self._reset_structures()
        # Muat data awal default agar aplikasi langsung siap digunakan
        self._seed_default_data()

    def _reset_structures(self):
        """Menginisialisasi atau mereset seluruh struktur data hotel."""
        self.rooms_array = DynamicArray(initial_capacity=10)
        self.rooms_bst = BinarySearchTree()
        self.guests_table = HashTable(initial_capacity=16, load_factor_threshold=0.75)
        self.checkin_queue = Queue()
        self.reservation_history = LinkedList()
        self.undo_stack = Stack()
        self.areas_array = DynamicArray(initial_capacity=12)
        self.hotel_map = Graph(is_directed=False, is_weighted=True)

        self._reservation_counter = 1
        self._transaction_counter = 1
        self._area_counter = 1


    # A. MANAJEMEN KAMAR (Dynamic Array + BST)

    def add_room(self, room_id: int, room_type: str, price: float, status: str = Room.STATUS_TERSEDIA) -> bool:
        """Menambahkan kamar baru ke Dynamic Array dan mengindeksnya ke BST."""
        # Cek apakah kamar sudah ada di BST
        if self.rooms_bst.search(room_id) is not None:
            return False  # ID Kamar duplikat

        new_room = Room(room_id, room_type, price, status)
        self.rooms_array.append(new_room)
        self.rooms_bst.insert(room_id, new_room)
        return True

    def find_room(self, room_id: int) -> Room:
        """Mencari kamar secara cepat menggunakan BST. O(log n)"""
        return self.rooms_bst.search(int(room_id))

    def update_room_status(self, room_id: int, new_status: str, record_undo: bool = True) -> bool:
        """Mengubah status kamar dan mencatat aksi ke Stack untuk fitur Undo."""
        room = self.find_room(room_id)
        if not room:
            return False

        old_status = room.status
        room.status = new_status

        if record_undo:
            self.undo_stack.push({
                "action": "UPDATE_ROOM_STATUS",
                "room_id": room_id,
                "old_status": old_status,
                "new_status": new_status,
                "description": f"Ubah status Kamar {room_id} dari '{old_status}' menjadi '{new_status}'"
            })
        return True

    def get_all_rooms_sorted(self) -> list:
        """Mengambil seluruh kamar yang terurut menaik (Ascending) via BST Inorder Traversal."""
        inorder_result = self.rooms_bst.inorder()
        return [room for _, room in inorder_result]

    def delete_room(self, room_id: int) -> bool:
        """Menghapus kamar dari BST dan Dynamic Array berdasarkan ID Kamar."""
        room_id = int(room_id)
        room = self.find_room(room_id)
        if not room or room.status == Room.STATUS_TERISI:
            return False

        deleted_from_bst = self.rooms_bst.delete(room_id)
        if not deleted_from_bst:
            return False

        for i in range(self.rooms_array.size()):
            if self.rooms_array.get(i).room_id == room_id:
                self.rooms_array.delete_at(i)
                break
        return True


    # B. MANAJEMEN TAMU (Hash Table Mandiri)

    def register_guest(self, guest_id: str, name: str, contact: str) -> bool:
        """Mendaftarkan profil tamu ke Hash Table. O(1)"""
        if self.guests_table.search(guest_id) is not None:
            return False  # ID Tamu sudah ada

        new_guest = Guest(guest_id, name, contact)
        self.guests_table.insert(guest_id, new_guest)
        return True

    def find_guest(self, guest_id: str) -> Guest:
        """Mencari tamu instan berdasarkan ID Tamu via Hash Table. Rata-rata O(1)"""
        return self.guests_table.search(guest_id)

    def delete_guest(self, guest_id: str) -> bool:
        """Menghapus data tamu dari Hash Table berdasarkan ID Tamu. O(1)"""
        return self.guests_table.delete(guest_id)

    def get_all_guests(self) -> list:
        """Mengumpulkan seluruh tamu yang tersimpan dalam bucket Hash Table."""
        guests = []
        for head in self.guests_table.buckets:
            current = head
            while current is not None:
                guests.append(current.value)
                current = current.next
        return guests


    # C. MANAJEMEN RESERVASI & TRANSAKSI (Linked List + Stack)

    def create_reservation(
        self,
        guest_id: str,
        room_id: int,
        check_in_date: str,
        check_out_date: str,
        payment_status: str = Transaction.STATUS_LUNAS
    ) -> Reservation:
        """Membuat reservasi baru, mencatat transaksi, dan menyimpannya di Linked List."""
        guest = self.find_guest(guest_id)
        if not guest:
            raise ValueError(f"Tamu dengan ID '{guest_id}' belum terdaftar di sistem!")

        room = self.find_room(room_id)
        if not room:
            raise ValueError(f"Kamar nomor '{room_id}' tidak ditemukan!")
        if not room.is_available():
            raise ValueError(f"Kamar {room_id} saat ini sedang {room.status} (tidak tersedia)!")

        res_id = f"RSV{self._reservation_counter:03d}"
        trx_id = f"TRX{self._transaction_counter:03d}"
        self._reservation_counter += 1
        self._transaction_counter += 1

        tx = Transaction(trx_id, res_id, room.price, payment_status)
        res = Reservation(res_id, guest_id, room_id, check_in_date, check_out_date, Reservation.STATUS_BOOKING, tx)

        # Simpan ke riwayat Linked List
        self.reservation_history.insert_last(res)

        # Ubah status kamar jadi Terisi/Booking
        room.status = Room.STATUS_TERISI

        # Catat ke Undo Stack
        self.undo_stack.push({
            "action": "CREATE_RESERVATION",
            "reservation": res,
            "room_id": room_id,
            "description": f"Pembuatan Reservasi [{res_id}] untuk Tamu {guest.name} di Kamar {room_id}"
        })

        return res

    def find_reservation(self, res_id: str) -> Reservation:
        """Mencari reservasi di Linked List berdasarkan ID Reservasi. O(n)"""
        return self.reservation_history.search(lambda r: r.reservation_id == res_id)

    def cancel_reservation(self, res_id: str) -> bool:
        """Membatalkan reservasi, mengosongkan kamar, dan mencatat aksi ke Stack."""
        res = self.find_reservation(res_id)
        if not res:
            return False
        if res.status == Reservation.STATUS_CANCELLED:
            return False

        old_res_status = res.status
        res.status = Reservation.STATUS_CANCELLED

        # Kembalikan status kamar jadi Tersedia
        room = self.find_room(res.room_id)
        old_room_status = room.status if room else Room.STATUS_TERISI
        if room:
            room.status = Room.STATUS_TERSEDIA

        # Catat ke Undo Stack
        self.undo_stack.push({
            "action": "CANCEL_RESERVATION",
            "reservation": res,
            "old_res_status": old_res_status,
            "old_room_status": old_room_status,
            "description": f"Pembatalan Reservasi [{res_id}] Kamar {res.room_id}"
        })

        return True

    def checkout_reservation(self, res_id: str) -> bool:
        """Memproses check-out tamu, mengubah status reservasi selesai dan kamar tersedia."""
        res = self.find_reservation(res_id)
        if not res or res.status != Reservation.STATUS_CHECKED_IN:
            return False

        old_res_status = res.status
        res.status = Reservation.STATUS_CHECKED_OUT

        room = self.find_room(res.room_id)
        old_room_status = room.status if room else Room.STATUS_TERISI
        if room:
            room.status = Room.STATUS_TERSEDIA

        self.undo_stack.push({
            "action": "CHECKOUT_RESERVATION",
            "reservation": res,
            "old_res_status": old_res_status,
            "old_room_status": old_room_status,
            "description": f"Check-out Reservasi [{res_id}] Kamar {res.room_id}"
        })
        return True

    def delete_reservation_history(self, res_id: str) -> bool:
        """Menghapus catatan riwayat reservasi dari Linked List (hanya jika sudah selesai/dibatalkan)."""
        res = self.find_reservation(res_id)
        if not res:
            return False
        if res.status not in (Reservation.STATUS_CHECKED_OUT, Reservation.STATUS_CANCELLED):
            return False
        return self.reservation_history.delete(lambda r: r.reservation_id == res_id)


    # D. ANTREAN CHECK-IN (Queue Mandiri - FIFO)

    def enqueue_checkin(self, res_id: str) -> bool:
        """Memasukkan tamu yang datang ke dalam antrean resepsionis (FIFO)."""
        res = self.find_reservation(res_id)
        if not res:
            return False
        if res.status != Reservation.STATUS_BOOKING:
            return False

        # Cek apakah sudah ada di antrean
        curr = self.checkin_queue.front
        while curr:
            if curr.data == res_id:
                return False  # Sudah antre
            curr = curr.next

        self.checkin_queue.enqueue(res_id)
        return True

    def process_next_checkin(self) -> Reservation:
        """Memproses tamu terdepan dalam antrean check-in (Dequeue)."""
        if self.checkin_queue.is_empty():
            return None

        res_id = self.checkin_queue.dequeue()
        res = self.find_reservation(res_id)
        if res:
            res.status = Reservation.STATUS_CHECKED_IN
            # Catat aksi ke Stack
            self.undo_stack.push({
                "action": "PROCESS_CHECKIN",
                "reservation": res,
                "description": f"Check-in Tamu untuk Reservasi [{res_id}]"
            })
        return res


    # E. SISTEM ROLLBACK / UNDO AKSI (Stack Mandiri - LIFO)

    def undo_last_action(self):
        """
        Mengambil aksi terakhir dari Stack dan membalikkan efeknya (Rollback).
        Prinsip LIFO (Last In, First Out).
        """
        if self.undo_stack.is_empty():
            return None

        last_action = self.undo_stack.pop()
        action_type = last_action["action"]

        if action_type == "UPDATE_ROOM_STATUS":
            room = self.find_room(last_action["room_id"])
            if room:
                room.status = last_action["old_status"]

        elif action_type == "CREATE_RESERVATION":
            res = last_action["reservation"]
            res.status = Reservation.STATUS_CANCELLED
            room = self.find_room(last_action["room_id"])
            if room:
                room.status = Room.STATUS_TERSEDIA

        elif action_type == "CANCEL_RESERVATION":
            res = last_action["reservation"]
            res.status = last_action["old_res_status"]
            room = self.find_room(res.room_id)
            if room:
                room.status = last_action["old_room_status"]

        elif action_type == "PROCESS_CHECKIN":
            res = last_action["reservation"]
            res.status = Reservation.STATUS_BOOKING
            # Kembalikan ke depan antrean (atau antre ulang)

        elif action_type == "CHECKOUT_RESERVATION":
            res = last_action["reservation"]
            res.status = last_action["old_res_status"]
            room = self.find_room(res.room_id)
            if room:
                room.status = last_action["old_room_status"]

        return last_action


    # F. MANAJEMEN AREA / PETA HOTEL (Graph Adjacency List)

    def _ensure_area_registered(self, area_name: str):
        """Mendaftarkan Area sebagai entitas di areas_array jika belum ada."""
        for i in range(self.areas_array.size()):
            if self.areas_array.get(i).name.lower() == area_name.lower():
                return
        area_id = f"AR{self._area_counter:02d}"
        self._area_counter += 1
        self.areas_array.append(Area(area_id, area_name))

    def add_area_connection(self, area_a: str, area_b: str, distance: int):
        """Menambahkan jalur keterhubungan dua area ke Graph beserta jarak (meter)."""
        self._ensure_area_registered(area_a)
        self._ensure_area_registered(area_b)
        self.hotel_map.add_edge(area_a, area_b, weight=distance)

    def get_all_areas(self) -> list:
        """Mengembalikan daftar seluruh simpul area yang terdaftar."""
        return [self.areas_array.get(i) for i in range(self.areas_array.size())]


    # G. INISIALISASI DATA SIMULASI (SEED DATA)

    def _seed_default_data(self):
        """Mengisi data simulasi awal kamar, tamu, dan peta area."""
        # 1. Data Kamar (urutan dimasukkan agar BST awal lebih seimbang / balanced)
        default_rooms = [
            (205, "Deluxe", 550000),
            (102, "Standard", 350000),
            (301, "Suite", 950000),
            (101, "Standard", 350000),
            (105, "Standard", 350000),
            (201, "Deluxe", 550000),
            (210, "Deluxe", 550000),
            (305, "Suite", 950000),
            (401, "Presidential", 2500000),
        ]
        for r_id, r_type, price in default_rooms:
            self.add_room(r_id, r_type, price)

        # 2. Data Tamu Simulasi
        default_guests = [
            ("TM001", "Budi Santoso", "081234567890"),
            ("TM002", "Siti Aminah", "081298765432"),
            ("TM003", "Ahmad Fauzi", "081311223344"),
            ("TM004", "Dewi Lestari", "081544332211"),
            ("TM005", "Rian Pratama", "081877665544"),
        ]
        for g_id, name, phone in default_guests:
            self.register_guest(g_id, name, phone)

        # 3. Data Peta Area Hotel (Graph)
        default_edges = [
            ("Lobby Resepsionis", "Restoran Utama", 25),
            ("Lobby Resepsionis", "Lift Utama", 15),
            ("Lift Utama", "Lorong Kamar Lt 1", 10),
            ("Lift Utama", "Lorong Kamar Lt 2", 15),
            ("Lift Utama", "Lorong Kamar Lt 3", 20),
            ("Lift Utama", "Pusat Kebugaran & Gym", 35),
            ("Restoran Utama", "Kolam Renang Outdoor", 30),
            ("Kolam Renang Outdoor", "Spa & Sauna", 20),
            ("Lift Utama", "Ballroom Acara", 45),
            ("Lift Utama", "Rooftop Sky Lounge", 50),
        ]
        for area_a, area_b, dist in default_edges:
            self.add_area_connection(area_a, area_b, dist)

        # 4. Buat 2 Reservasi Awal
        r1 = self.create_reservation("TM001", 101, "2026-12-01", "2026-12-03")
        r2 = self.create_reservation("TM002", 201, "2026-12-05", "2026-12-08")

        # Masukkan 1 tamu ke antrean check-in
        self.enqueue_checkin(r1.reservation_id)
        # Kosongkan stack undo dari proses seeding agar stack siap dipakai user
        while not self.undo_stack.is_empty():
            self.undo_stack.pop()

    def load_dataset_from_json(self, json_path: str) -> dict:
        """Memuat dataset simulasi (mis. 100 record) dari file JSON ke seluruh struktur data."""
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self._reset_structures()

        for r in data.get("rooms", []):
            self.add_room(r["room_id"], r["room_type"], r["price"], r.get("status", Room.STATUS_TERSEDIA))

        for g in data.get("guests", []):
            self.register_guest(g["guest_id"], g["name"], g["contact"])

        for area in data.get("areas", []):
            self.add_area_connection(area["from"], area["to"], area["distance"])

        # Muat maksimal beberapa reservasi awal ke antrean agar realistis
        reservations = data.get("reservations", [])
        for idx, res_data in enumerate(reservations):
            res = self.create_reservation(
                res_data["guest_id"],
                res_data["room_id"],
                res_data["check_in_date"],
                res_data["check_out_date"],
                res_data.get("payment_status", Transaction.STATUS_LUNAS),
            )
            if idx < 5:
                self.enqueue_checkin(res.reservation_id)

        while not self.undo_stack.is_empty():
            self.undo_stack.pop()

        return {
            "rooms": self.rooms_array.size(),
            "guests": self.guests_table.size,
            "reservations": self.reservation_history.size(),
            "areas": self.areas_array.size(),
        }


# --- PENGUJIAN MANDIRI SERVICE ---
if __name__ == "__main__":
    print("=== PENGUJIAN HOTEL MANAGER (INTEGRASI SELURUH STRUKTUR DATA) ===")
    mgr = HotelManager()

    print("\n1. Daftar Seluruh Kamar (BST Inorder Traversal - Terurut):")
    for room in mgr.get_all_rooms_sorted():
        print(f"   {room}")

    print("\n2. Pencarian Tamu di Hash Table:")
    tamu = mgr.find_guest("TM001")
    print(f"   Hasil: {tamu}")

    print("\n3. Antrean Check-in (Queue FIFO):")
    mgr.checkin_queue.display()

    print("\n4. Memproses Check-in Tamu Terdepan (Dequeue):")
    res_checked = mgr.process_next_checkin()
    print(f"   Berhasil Check-in: {res_checked}")

    print("\n5. Menguji Fitur UNDO (Stack LIFO):")
    print(f"   Aksi teratas di Stack: {mgr.undo_stack.peek()['description']}")
    undone = mgr.undo_last_action()
    print(f"   -> UNDO BERHASIL: {undone['description']}")
    print(f"   Status reservasi setelah di-undo: {mgr.find_reservation('RSV001').status}")
