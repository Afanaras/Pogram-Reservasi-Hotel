"""
Model Entitas: Kamar (Room)
Menyimpan informasi kamar hotel untuk disimpan di Dynamic Array dan diindeks di BST.
"""

class Room:
    STATUS_TERSEDIA = "Tersedia"
    STATUS_TERISI = "Terisi"
    STATUS_MAINTENANCE = "Pemeliharaan"

    def __init__(self, room_id: int, room_type: str, price: float, status: str = STATUS_TERSEDIA):
        self.room_id = int(room_id)       # Contoh: 101, 205 (angka mempermudah BST perbandingan)
        self.room_type = room_type        # Standard, Deluxe, Suite, Presidential
        self.price = float(price)         # Harga per malam dalam Rupiah
        self.status = status              # Tersedia, Terisi, Pemeliharaan

    def is_available(self) -> bool:
        return self.status == self.STATUS_TERSEDIA

    def __str__(self) -> str:
        return f"Kamar {self.room_id} | Tipe: {self.room_type:<12} | Rp {self.price:,.0f}/malam | Status: {self.status}"

    def to_dict(self) -> dict:
        return {
            "room_id": self.room_id,
            "room_type": self.room_type,
            "price": self.price,
            "status": self.status
        }
