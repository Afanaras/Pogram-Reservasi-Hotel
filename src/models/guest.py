"""
Model Entitas: Tamu (Guest)
Menyimpan informasi identitas tamu hotel untuk disimpan di Hash Table.
"""

class Guest:
    def __init__(self, guest_id: str, name: str, contact: str):
        self.guest_id = guest_id 
        self.name = name        
        self.contact = contact

    def __str__(self) -> str:
        return f"[{self.guest_id}] {self.name} (Kontak: {self.contact})"

    def to_dict(self) -> dict:
        return {
            "guest_id": self.guest_id,
            "name": self.name,
            "contact": self.contact
        }
