"""
Model Entitas: Area / Fasilitas Hotel
Menyimpan informasi simpul/titik lokasi pada Graph peta hotel.
"""

class Area:
    def __init__(self, area_id: str, name: str, description: str = ""):
        self.area_id = area_id    
        self.name = name              
        self.description = description

    def __str__(self) -> str:
        return f"[{self.area_id}] {self.name}"
