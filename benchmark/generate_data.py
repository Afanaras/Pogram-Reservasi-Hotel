"""
Generator Dataset Simulasi (Fiktif) untuk Sistem Manajemen Reservasi Hotel.
Menghasilkan data simulasi untuk ukuran n = 100, 1.000, atau 10.000 record
dan menyimpan dataset utama minimal 100 record ke data/sample_100.json.
"""

import json
import os
import random


FIRST_NAMES = [
    "Adi", "Budi", "Citra", "Dewi", "Eko", "Fitri", "Gilang", "Hana",
    "Indra", "Joko", "Kartika", "Lukman", "Maya", "Nadia", "Oki", "Putri",
    "Rian", "Siti", "Tari", "Umar", "Vina", "Wahyu", "Yusuf", "Zahra"
]

LAST_NAMES = [
    "Pratama", "Santoso", "Lestari", "Wijaya", "Kusuma", "Hidayat",
    "Permata", "Nugroho", "Saputra", "Rahmawati", "Utami", "Setiawan"
]

ROOM_CATALOG = [
    ("Standard", 350000),
    ("Deluxe", 550000),
    ("Suite", 950000),
    ("Presidential", 2500000),
]


def generate_dataset(n: int = 100, seed: int = 42) -> dict:
    """Menghasilkan n data simulasi untuk Room, Guest, dan Reservation."""
    rng = random.Random(seed)

    # 1. Generate n Kamar dengan ID acak (agar BST tidak degenerate/skewed)
    room_ids = list(range(101, 101 + n))
    rng.shuffle(room_ids)

    rooms = []
    for rid in room_ids:
        rtype, price = rng.choice(ROOM_CATALOG)
        rooms.append({
            "room_id": rid,
            "room_type": rtype,
            "price": price,
            "status": "Tersedia"
        })

    # 2. Generate n Tamu Simulasi
    guests = []
    for i in range(1, n + 1):
        fname = rng.choice(FIRST_NAMES)
        lname = rng.choice(LAST_NAMES)
        guests.append({
            "guest_id": f"TM{i:05d}",
            "name": f"{fname} {lname} {i}",
            "contact": f"0800-0000-{i:04d}"
        })

    # 3. Generate n Reservasi Simulasi
    reservations = []
    for i in range(n):
        day = (i % 20) + 1
        reservations.append({
            "reservation_id": f"RSV{i + 1:05d}",
            "guest_id": guests[i]["guest_id"],
            "room_id": rooms[i]["room_id"],
            "check_in_date": f"2026-12-{day:02d}",
            "check_out_date": f"2026-12-{day + 2:02d}",
            "status": "Booking",
            "payment_status": "Lunas" if i % 4 != 0 else "Menunggu Pembayaran"
        })

    # 4. Data Area Hotel (Graph)
    areas = [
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

    return {
        "metadata": {
            "description": "Dataset Simulasi Sistem Reservasi Hotel (Kasus 6)",
            "record_count": n,
            "is_simulated": True
        },
        "rooms": rooms,
        "guests": guests,
        "reservations": reservations,
        "areas": [
            {"from": a, "to": b, "distance": d} for a, b, d in areas
        ]
    }


def save_sample_dataset(n: int = 100, output_path: str = None) -> str:
    """Menyimpan dataset simulasi ke file JSON."""
    if output_path is None:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        output_path = os.path.join(base_dir, "data", f"sample_{n}.json")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    dataset = generate_dataset(n=n)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2)
    return output_path


if __name__ == "__main__":
    path = save_sample_dataset(100)
    print(f"[OK] Dataset simulasi 100 record berhasil dibuat di: {path}")
