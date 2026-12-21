"""
Modul: Stack (Tumpukan)
Prinsip: LIFO (Last In, First Out) - Elemen terakhir yang masuk adalah yang pertama keluar.
Implementasi: Menggunakan struktur berantai (Linked-based Stack dengan Node).
Penggunaan di Hotel: Menyimpan riwayat aksi terakhir (misal: perubahan status reservasi) untuk fitur UNDO.
"""

class Node:
    """Node mewakili satu elemen dalam Stack."""
    def __init__(self, data):
        self.data = data      
        self.next = None      


class Stack:
    """Implementasi Stack mandiri (tanpa library bawaan)."""
    def __init__(self):
        self.top = None       
        self._size = 0       

    def is_empty(self) -> bool:
        """Mengecek apakah stack sedang kosong. O(1)"""
        return self.top is None

    def size(self) -> int:
        """Mengembalikan jumlah elemen dalam stack. O(1)"""
        return self._size

    def push(self, data):
        """
        Menambahkan elemen baru ke tumpukan paling atas.
        Kompleksitas: O(1)
        """
        new_node = Node(data)
        new_node.next = self.top   
        self.top = new_node       
        self._size += 1

    def pop(self):
        """
        Mengambil dan menghapus elemen dari tumpukan paling atas (LIFO).
        Kompleksitas: O(1)
        Mengembalikan None jika stack kosong.
        """
        if self.is_empty():
            return None
        
        popped_node = self.top
        self.top = self.top.next   
        self._size -= 1
        return popped_node.data

    def peek(self):
        """
        Melihat elemen teratas tanpa menghapusnya.
        Kompleksitas: O(1)
        """
        if self.is_empty():
            return None
        return self.top.data

    def display(self):
        """Menampilkan seluruh elemen dalam stack dari atas ke bawah."""
        if self.is_empty():
            print("[Stack Kosong]")
            return

        print("--- TOP (Paling Atas) ---")
        current = self.top
        while current is not None:
            print(f"| {current.data}")
            current = current.next
        print("--- BOTTOM (Dasar) ---")


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN STACK (LIFO) ===")
    undo_stack = Stack()

    print("\n1. Memasukkan aksi ke Stack (Push):")
    undo_stack.push("Aksi 1: Reservasi Kamar 101 dibuat (Booking)")
    undo_stack.push("Aksi 2: Tamu bayar DP (Status -> DP)")
    undo_stack.push("Aksi 3: Tamu ganti tipe kamar ke Deluxe")
    undo_stack.display()

    print(f"\n2. Mengintip aksi paling baru (Peek): {undo_stack.peek()}")

    print("\n3. Melakukan Pembatalan / UNDO (Pop):")
    aksi_batal = undo_stack.pop()
    print(f"-> Dibatalkan: {aksi_batal}")

    print("\n4. Kondisi Stack sekarang:")
    undo_stack.display()
