"""
Modul: Hash Table (Tabel Hash) Mandiri
Prinsip: Pemetaan Key-Value menggunakan Fungsi Hash ke dalam slot indeks array.
Metode Penanganan Tabrakan (Collision Handling): Separate Chaining (Rantai Node).
Penggunaan di Hotel: Menyimpan profil data tamu berdasarkan ID Tamu untuk pencarian instan O(1).
"""

class HashNode:
    def __init__(self, key, value):
        self.key = key 
        self.value = value    
        self.next = None       


class HashTable:
    """Implementasi Hash Table."""
    def __init__(self, initial_capacity: int = 8, load_factor_threshold: float = 0.75):
        self.capacity = initial_capacity          
        self.size = 0                            
        self.threshold = load_factor_threshold      
        self.buckets = [None] * self.capacity

    def _hash_function(self, key) -> int:
        """
        Fungsi Hash(Polynomial Rolling Hash).
        Mengubah string key menjadi indeks array dalam rentang [0, capacity - 1].
        Kompleksitas: O(k), di mana k adalah panjang karakter key.
        """
        key_str = str(key)
        hash_val = 0
        prime = 31 
        for char in key_str:
            hash_val = (hash_val * prime + ord(char)) % self.capacity
        return hash_val

    def get_load_factor(self) -> float:
        """
        Menghitung Load Factor: alpha = n / m
        n: jumlah elemen, m: kapasitas slot
        """
        return self.size / self.capacity

    def _resize(self):
        """
        Menggandakan kapasitas tabel (m -> 2m) dan melakukan REHASHING seluruh data lama.
        Kompleksitas: O(n)
        """
        old_buckets = self.buckets
        old_capacity = self.capacity

        self.capacity = old_capacity * 2
        self.buckets = [None] * self.capacity
        self.size = 0 

        for head in old_buckets:
            current = head
            while current is not None:
                self.insert(current.key, current.value, trigger_resize=False)
                current = current.next

    def insert(self, key, value, trigger_resize: bool = True):
        """
        Menyisipkan pasangan key-value ke Hash Table.
        Jika key sudah ada, perbarui nilainya.
        Jika slot sudah terisi key lain (collision), tambahkan ke rantai (chaining).
        Kompleksitas: Rata-rata O(1), Terburuk O(n) jika semua tabrakan.
        """
        index = self._hash_function(key)
        current = self.buckets[index]

        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self.size += 1

        if trigger_resize and self.get_load_factor() > self.threshold:
            self._resize()

    def search(self, key):
        """
        Mencari data berdasarkan key.
        Kompleksitas: Rata-rata O(1), Terburuk O(n).
        """
        index = self._hash_function(key)
        current = self.buckets[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def delete(self, key) -> bool:
        """
        Menghapus data berdasarkan key.
        Kompleksitas: Rata-rata O(1), Terburuk O(n).
        """
        index = self._hash_function(key)
        current = self.buckets[index]
        prev = None

        while current is not None:
            if current.key == key:
                if prev is None:
                    # Hapus node di kepala bucket
                    self.buckets[index] = current.next
                else:
                    # Hapus node di tengah atau akhir rantai
                    prev.next = current.next
                self.size -= 1
                return True
            prev = current
            current = current.next

        return False

    def display_table(self):
        """Menampilkan peta isi seluruh bucket untuk melihat letak data dan collision."""
        print(f"\n--- ISI HASH TABLE (Ukuran: {self.size}, Kapasitas: {self.capacity}, Load Factor: {self.get_load_factor():.2f}) ---")
        for i in range(self.capacity):
            chain = []
            current = self.buckets[i]
            while current is not None:
                chain.append(f"({current.key} => {current.value})")
                current = current.next

            if chain:
                status_collision = " [COLLISION TERJADI]" if len(chain) > 1 else ""
                print(f"Bucket [{i:2d}]: {' -> '.join(chain)}{status_collision}")
            else:
                print(f"Bucket [{i:2d}]: [KOSONG]")
        print("-------------------------------------------------------------------------")

    def get_collision_info(self) -> list:
        """Mengambil data bucket mana saja yang mengalami collision untuk demonstrasi."""
        collisions = []
        for i in range(self.capacity):
            count = 0
            keys = []
            curr = self.buckets[i]
            while curr:
                count += 1
                keys.append(curr.key)
                curr = curr.next
            if count > 1:
                collisions.append((i, keys))
        return collisions


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN HASH TABLE (SEPARATE CHAINING) ===")
    ht = HashTable(initial_capacity=4, load_factor_threshold=0.75)

    print("\n1. Memasukkan data tamu (Kapasitas awal = 4, Threshold = 0.75):")
    ht.insert("TM001", "Budi Santoso - 08123456789")
    ht.insert("TM002", "Siti Aminah - 08129876543")
    ht.display_table()

    print("\n2. Memasukkan elemen ke-3 (Load factor 3/4 = 0.75, batas ambang):")
    ht.insert("TM003", "Ahmad Fauzi - 08131122334")
    ht.display_table()

    print("\n3. Memasukkan elemen ke-4 (Load factor > 0.75 -> Memicu Auto-Resizing 2x lipat jadi 8):")
    ht.insert("TM004", "Dewi Lestari - 08154433221")
    ht.display_table()

    print("\n4. Mencari Tamu TM002 (Search):")
    tamu = ht.search("TM002")
    print(f"-> Hasil: {tamu}")

    print("\n5. Menghapus Tamu TM001 (Delete):")
    ht.delete("TM001")
    ht.display_table()

    print("\n6. Demonstrasi Tabrakan (Collision):")
    # Memasukkan data dengan key yang sengaja dibuat tabrakan
    ht.insert("TM010", "Eko Prasetyo - 08198877665")
    ht.insert("TM018", "Fitri Handayani - 08167788990")
    ht.display_table()

    collision_list = ht.get_collision_info()
    if collision_list:
        for idx, keys in collision_list:
            print(f"-> Tabrakan terdeteksi di Index [{idx}] pada keys: {keys}")
            print(f"   Penanganan: Keduanya dihubungkan melalui pointer berantai (Separate Chaining).")
    else:
        print("-> Belum ada collision.")
