"""
Modul: Singly Linked List
Penggunaan di Hotel: Menyimpan riwayat reservasi tamu secara berurutan.
"""

class Node:
    def __init__(self, data):
        self.data = data    


class LinkedList:
    """Implementasi Singly Linked List."""
    def __init__(self):
        self.head = None   
        self.tail = None    
        self._size = 0      

    def is_empty(self) -> bool:
        """Kompleksitas O(1)"""
        return self.head is None

    def size(self) -> int:
        """Kompleksitas : O(1)"""
        return self._size

    def insert_first(self, data):
        """
        Menambahkan elemen di awal list.
        Kompleksitas: O(1)
        """
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self._size += 1

    def insert_last(self, data):
        """
        Menambahkan elemen di akhir list.
        Kompleksitas: O(1)
        """
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def search(self, condition_func):
        """
        Mencari data pertama yang memenuhi kondisi.
        Mengembalikan data jika ditemukan, None jika tidak.
        """
        current = self.head
        while current is not None:
            if condition_func(current.data):
                return current.data
            current = current.next
        return None

    def delete(self, condition_func) -> bool:
        """
        Menghapus elemen pertama yang memenuhi kriteria fungsi condition_func.
        Kompleksitas: O(n)
        Mengembalikan True jika ada yang dihapus, False jika tidak ditemukan.
        """
        if self.is_empty():
            return False
        
        if condition_func(self.head.data):
            self.head = self.head.next
            self._size -= 1
            if self.head is None: 
                self.tail = None
            return True

        current = self.head
        while current.next is not None:
            if condition_func(current.next.data):
                node_to_delete = current.next
                current.next = node_to_delete.next
                if node_to_delete == self.tail: 
                    self.tail = current
                self._size -= 1
                return True 
            current = current.next

        return False

    def traversal(self):
        """
        Menelusuri dan menampilkan seluruh isi list dari awal hingga akhir.
        Kompleksitas: O(n)
        """
        if self.is_empty():
            print("[Riwayat Kosong]")
            return

        current = self.head
        urutan = 1
        while current is not None:
            print(f"[{urutan}] {current.data}")
            current = current.next
            urutan += 1

    def to_list(self) -> list:
        """Konversi data node ke Python list biasa untuk kemudahan iterasi jika diperlukan."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __iter__(self):
        """Mendukung perulangan `for item in linked_list:`"""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN LINKED LIST ===")
    history = LinkedList()

    print("\n1. Menambahkan Riwayat Reservasi (insert_last):")
    history.insert_last({"id_res": "RSV001", "kamar": "K101", "tamu": "Andi", "status": "Selesai"})
    history.insert_last({"id_res": "RSV002", "kamar": "K102", "tamu": "Budi", "status": "Dibatalkan"})
    history.insert_last({"id_res": "RSV003", "kamar": "K103", "tamu": "Citra", "status": "Aktif"})
    history.traversal()

    print("\n2. Mencari riwayat dengan ID 'RSV002' (search):")
    found = history.search(lambda r: r["id_res"] == "RSV002")
    print(f"-> Ditemukan: {found}")

    print("\n3. Menghapus riwayat reservasi yang Dibatalkan (delete):")
    is_deleted = history.delete(lambda r: r["status"] == "Dibatalkan")
    print(f"-> Berhasil dihapus? {is_deleted}")

    print("\n4. Kondisi Linked List setelah penghapusan:")
    history.traversal()
