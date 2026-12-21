"""
Modul: Dynamic Array (Array Dinamis)
Penggunaan di Hotel: Menyimpan inventaris seluruh kamar hotel.
"""

class DynamicArray:
    """
    Implementasi Array Dinamis manual.
    Menunjukkan secara transparan bagaimana kapasitas dialokasikan dan digandakan saat penuh.
    """
    def __init__(self, initial_capacity: int = 4):
        self.capacity = initial_capacity          # Kapasitas slot total
        self.length = 0                           # Jumlah elemen yang terisi
        self._data = [None] * self.capacity       # Alokasi slot memori awal

    def __len__(self) -> int:
        return self.length

    def size(self) -> int:
        """Mengembalikan jumlah elemen yang ada saat ini.
         Kompleksitas: O(1)"""
        return self.length

    def is_empty(self) -> bool:
        """Mengecek apakah array kosong.
         Kompleksitas: O(1)"""
        return self.length == 0

    def _resize(self, new_capacity: int):
        """
        Menggandakan kapasitas memori saat array penuh.
        Membuat wadah baru dan menyalin elemen lama ke wadah baru.
        Kompleksitas: O(n) saat resize.
        """
        new_data = [None] * new_capacity
        for i in range(self.length):
            new_data[i] = self._data[i]
        self._data = new_data
        self.capacity = new_capacity

    def append(self, element):
        """
        Menambahkan elemen baru di akhir array.
        Otomatis melipatgandakan kapasitas jika array sudah penuh.
        Kompleksitas: O(1)
        """
        if self.length == self.capacity:
            self._resize(2 * self.capacity)  # Menggandakan kapasitas 2x lipat

        self._data[self.length] = element
        self.length += 1

    def get(self, index: int):
        """
        Mengakses elemen pada indeks tertentu.
        Kompleksitas: O(1)
        """
        if index < 0 or index >= self.length:
            raise IndexError(f"Indeks {index} berada di luar jangkauan (0 - {self.length - 1})")
        return self._data[index]

    def set(self, index: int, new_value):
        """
        Mengubah nilai elemen pada indeks tertentu.
        Kompleksitas: O(1)
        """
        if index < 0 or index >= self.length:
            raise IndexError(f"Indeks {index} berada di luar jangkauan (0 - {self.length - 1})")
        self._data[index] = new_value

    def delete_at(self, index: int):
        """
        Menghapus elemen pada indeks tertentu dan menggeser elemen di kanannya ke kiri.
        Kompleksitas: O(n)
        """
        if index < 0 or index >= self.length:
            raise IndexError(f"Indeks {index} berada di luar jangkauan (0 - {self.length - 1})")

        removed_value = self._data[index]
        for i in range(index, self.length - 1):
            self._data[i] = self._data[i + 1]

        self._data[self.length - 1] = None
        self.length -= 1
        return removed_value

    def display(self):
        """Menampilkan isi array beserta informasi kapasitasnya."""
        items = [str(self._data[i]) for i in range(self.length)]
        print(f"Items     : [{', '.join(items)}]")
        print(f"Status    : Terisi {self.length} / Kapasitas {self.capacity}")

    def __iter__(self):
        """Mendukung looping `for`"""
        for i in range(self.length):
            yield self._data[i]

    def __getitem__(self, index: int):
        return self.get(index)

    def __setitem__(self, index: int, value):
        self.set(index, value)


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN DYNAMIC ARRAY ===")
    rooms = DynamicArray(initial_capacity=2)

    print("\n1. Menambahkan kamar baru (Kapasitas awal = 2):")
    rooms.append("Kamar 101 (Standard)")
    rooms.display()

    rooms.append("Kamar 102 (Deluxe)")
    rooms.display()

    print("\n2. Menambahkan elemen ke-3 (Memicu Auto-Resizing 2x lipat jadi 4):")
    rooms.append("Kamar 103 (Suite)")
    rooms.display()

    print("\n3. Mengakses kamar di indeks 1 (get):", rooms.get(1))

    print("\n4. Mengubah data kamar di indeks 1 (set):")
    rooms.set(1, "Kamar 102 (Deluxe - Renovasi)")
    rooms.display()

    print("\n5. Menghapus kamar di indeks 0 (delete_at):")
    removed = rooms.delete_at(0)
    print(f"-> Kamar dihapus: {removed}")
    rooms.display()