"""
Modul: Queue (Antrean)
Prinsip: FIFO (First In, First Out) - Elemen pertama yang masuk adalah yang pertama keluar.
Implementasi: Menggunakan struktur berantai (Linked-based Queue dengan pointer front & rear).
Penggunaan di Hotel: Antrean tamu untuk proses check-in di resepsionis.
"""

class Node:
    """Node mewakili satu elemen dalam Queue."""
    def __init__(self, data):
        self.data = data      
        self.next = None    


class Queue:
    """Implementasi Queue."""
    def __init__(self):
        self.front = None  
        self.rear = None      
        self._size = 0      

    def is_empty(self) -> bool:
        """Kompleksitas : O(1)"""
        return self.front is None

    def size(self) -> int:
        """Kompleksitas : O(1)"""
        return self._size

    def enqueue(self, data):
        """
        Kompleksitas: O(1)
        """
        new_node = Node(data)
        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node  
            self.rear = new_node      
        self._size += 1

    def dequeue(self):
        """
        Melayani dan mengeluarkan elemen dari antrean paling depan (front) - FIFO.
        Kompleksitas: O(1)
        """
        if self.is_empty():
            return None

        served_node = self.front
        self.front = self.front.next 
        
        if self.front is None:
            self.rear = None

        self._size -= 1
        return served_node.data

    def peek(self):
        """
        Melihat elemen paling depan.
        Kompleksitas: O(1)
        """
        if self.is_empty():
            return None
        return self.front.data

    def display(self):
        """Menampilkan seluruh antrean dari depan ke belakang."""
        if self.is_empty():
            print("[Antrean Kosong]")
            return

        print("--- DEPAN (FRONT / Siap Dilayani) ---")
        current = self.front
        urutan = 1
        while current is not None:
            print(f"{urutan}. {current.data}")
            current = current.next
            urutan += 1
        print("--- BELAKANG (REAR / Baru Datang) ---")


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN QUEUE (FIFO) ===")
    antrean_checkin = Queue()

    print("\n1. Tamu berdatangan dan antre (Enqueue):")
    antrean_checkin.enqueue("Tamu A: Budi Santoso (ID: T001)")
    antrean_checkin.enqueue("Tamu B: Siti Aminah (ID: T002)")
    antrean_checkin.enqueue("Tamu C: Ahmad Fauzi (ID: T003)")
    antrean_checkin.display()

    print(f"\n2. Siapa yang giliran berikutnya? (Peek): {antrean_checkin.peek()}")

    print("\n3. Resepsionis melayani tamu pertama (Dequeue):")
    tamu_dilayani = antrean_checkin.dequeue()
    print(f"-> Berhasil Check-in: {tamu_dilayani}")

    print("\n4. Kondisi antrean sekarang:")
    antrean_checkin.display()
