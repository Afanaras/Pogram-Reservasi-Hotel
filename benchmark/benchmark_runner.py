"""
Benchmark Runner: Pengukuran Kinerja Waktu Eksekusi Struktur Data
  - Pengujian pada n = 100, 1.000, dan 10.000 record simulasi.
  - Operasi yang diuji: Insert (n data), Search (100 sampel acak), Delete (100 sampel acak).
  - Perbandingan 3 operasi terpilih terhadap struktur data alternatif (Subbab 5.2).
  - Menyimpan hasil tabel & grafik teks ke benchmark/hasil_benchmark.txt.
"""

import os
import platform
import random
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from benchmark.generate_data import generate_dataset
from src.structures.dynamic_array import DynamicArray
from src.structures.linked_list import LinkedList
from src.structures.bst import BinarySearchTree
from src.structures.hash_table import HashTable


SIZES = [100, 1000, 10000]
SAMPLE_QUERIES = 100


def measure_dynamic_array(rooms: list, query_ids: list) -> dict:
    arr = DynamicArray(initial_capacity=16)

    t0 = time.perf_counter()
    for r in rooms:
        arr.append(r)
    t_insert = time.perf_counter() - t0

    # Linear search untuk SAMPLE_QUERIES kamar
    t0 = time.perf_counter()
    for qid in query_ids:
        for i in range(arr.size()):
            if arr.get(i)["room_id"] == qid:
                break
    t_search = time.perf_counter() - t0

    # Delete SAMPLE_QUERIES kamar (cari indeks lalu delete_at)
    t0 = time.perf_counter()
    for qid in query_ids:
        for i in range(arr.size()):
            if arr.get(i)["room_id"] == qid:
                arr.delete_at(i)
                break
    t_delete = time.perf_counter() - t0

    return {"insert": t_insert, "search": t_search, "delete": t_delete}


def measure_linked_list(reservations: list, query_ids: list) -> dict:
    ll = LinkedList()

    t0 = time.perf_counter()
    for res in reservations:
        ll.insert_last(res)
    t_insert = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        ll.search(lambda r, target=qid: r["reservation_id"] == target)
    t_search = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        ll.delete(lambda r, target=qid: r["reservation_id"] == target)
    t_delete = time.perf_counter() - t0

    return {"insert": t_insert, "search": t_search, "delete": t_delete}


def measure_bst(rooms: list, query_ids: list) -> dict:
    bst = BinarySearchTree()

    t0 = time.perf_counter()
    for r in rooms:
        bst.insert(r["room_id"], r)
    t_insert = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        bst.search(qid)
    t_search = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        bst.delete(qid)
    t_delete = time.perf_counter() - t0

    return {"insert": t_insert, "search": t_search, "delete": t_delete}


def measure_hash_table(guests: list, query_ids: list) -> dict:
    ht = HashTable(initial_capacity=16, load_factor_threshold=0.75)

    t0 = time.perf_counter()
    for g in guests:
        ht.insert(g["guest_id"], g)
    t_insert = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        ht.search(qid)
    t_search = time.perf_counter() - t0

    t0 = time.perf_counter()
    for qid in query_ids:
        ht.delete(qid)
    t_delete = time.perf_counter() - t0

    return {"insert": t_insert, "search": t_search, "delete": t_delete}


def run_alternative_comparisons(n: int = 10000) -> list:
    """Membandingkan 3 operasi terpilih antara struktur data awal vs alternatif (Bab 5.2)."""
    dataset = generate_dataset(n=n, seed=99)
    rng = random.Random(99)
    rooms = dataset["rooms"]
    guests = dataset["guests"]

    room_queries = [r["room_id"] for r in rng.sample(rooms, 500)]
    guest_queries = [g["guest_id"] for g in rng.sample(guests, 500)]

    # 1. Pencarian Kamar (500 query): BST vs DynamicArray Linear Scan
    bst = BinarySearchTree()
    arr = DynamicArray()
    for r in rooms:
        bst.insert(r["room_id"], r)
        arr.append(r)

    t0 = time.perf_counter()
    for q in room_queries:
        bst.search(q)
    t_bst_search = time.perf_counter() - t0

    t0 = time.perf_counter()
    for q in room_queries:
        for i in range(arr.size()):
            if arr.get(i)["room_id"] == q:
                break
    t_arr_search = time.perf_counter() - t0

    # 2. Pencarian Tamu (500 query): HashTable vs LinkedList Linear Scan
    ht = HashTable(initial_capacity=16)
    ll_guests = LinkedList()
    for g in guests:
        ht.insert(g["guest_id"], g)
        ll_guests.insert_last(g)

    t0 = time.perf_counter()
    for q in guest_queries:
        ht.search(q)
    t_ht_search = time.perf_counter() - t0

    t0 = time.perf_counter()
    for q in guest_queries:
        ll_guests.search(lambda g, target=q: g["guest_id"] == target)
    t_ll_search = time.perf_counter() - t0

    # 3. Hapus Elemen Terdepan (500 kali, misal simulasi proses hapus antrean/riwayat awal):
    #    LinkedList (O(1) di head) vs DynamicArray delete_at(0) (O(n) karena geser elemen)
    arr_del = DynamicArray()
    ll_del = LinkedList()
    for i in range(n):
        arr_del.append(i)
        ll_del.insert_last(i)

    t0 = time.perf_counter()
    for i in range(500):
        # Hapus node paling depan (head)
        if ll_del.head is not None:
            ll_del.head = ll_del.head.next
            ll_del._size -= 1
    t_ll_front_del = time.perf_counter() - t0

    t0 = time.perf_counter()
    for _ in range(500):
        arr_del.delete_at(0)
    t_arr_front_del = time.perf_counter() - t0

    return [
        {
            "operasi": f"Pencarian 500 Kamar (n={n})",
            "awal": "BinarySearchTree",
            "t_awal": t_bst_search,
            "alternatif": "DynamicArray (Linear)",
            "t_alt": t_arr_search,
        },
        {
            "operasi": f"Pencarian 500 Tamu (n={n})",
            "awal": "HashTable",
            "t_awal": t_ht_search,
            "alternatif": "LinkedList (Linear)",
            "t_alt": t_ll_search,
        },
        {
            "operasi": f"Hapus 500 Data Pertama (n={n})",
            "awal": "LinkedList (Head)",
            "t_awal": t_ll_front_del,
            "alternatif": "DynamicArray delete_at(0)",
            "t_alt": t_arr_front_del,
        },
    ]


def build_ascii_bar_chart(title: str, items: list) -> list:
    """Membuat grafik batang ASCII sederhana untuk perbandingan waktu."""
    lines = [f"\n{title}"]
    max_val = max((val for _, val in items), default=0.000001)
    if max_val <= 0:
        max_val = 0.000001

    bar_width = 40
    for label, val in items:
        filled = int((val / max_val) * bar_width)
        bar = "#" * max(1, filled) if val > 0 else ""
        lines.append(f"  {label:<26} | {bar:<40} {val:.6f} dtk")
    return lines


def main():
    rng = random.Random(42)
    results = {
        "DynamicArray": {},
        "LinkedList": {},
        "BinarySearchTree": {},
        "HashTable": {},
    }

    for n in SIZES:
        dataset = generate_dataset(n=n, seed=42)
        rooms = dataset["rooms"]
        guests = dataset["guests"]
        reservations = dataset["reservations"]

        room_queries = [r["room_id"] for r in rng.sample(rooms, SAMPLE_QUERIES)]
        guest_queries = [g["guest_id"] for g in rng.sample(guests, SAMPLE_QUERIES)]
        res_queries = [r["reservation_id"] for r in rng.sample(reservations, SAMPLE_QUERIES)]

        results["DynamicArray"][n] = measure_dynamic_array(rooms, room_queries)
        results["LinkedList"][n] = measure_linked_list(reservations, res_queries)
        results["BinarySearchTree"][n] = measure_bst(rooms, room_queries)
        results["HashTable"][n] = measure_hash_table(guests, guest_queries)

    comparisons = run_alternative_comparisons(n=10000)

    # Susun laporan teks
    out_lines = []
    out_lines.append("=" * 82)
    out_lines.append("HASIL BENCHMARK KINERJA STRUKTUR DATA - RESERVASI HOTEL (KASUS 6)")
    out_lines.append("=" * 82)
    out_lines.append(f"Lingkungan Uji : Python {platform.python_version()} | OS {platform.system()} {platform.release()}")
    out_lines.append(f"Metode         : time.perf_counter() | Insert n data, Search & Delete {SAMPLE_QUERIES} sampel acak")
    out_lines.append("-" * 82)
    out_lines.append(f"{'Operasi':<10} | {'Struktur Data':<18} | {'100 data (dtk)':<14} | {'1.000 data (dtk)':<16} | {'10.000 data (dtk)':<17}")
    out_lines.append("-" * 82)

    for op in ["insert", "search", "delete"]:
        for struct_name in ["DynamicArray", "LinkedList", "BinarySearchTree", "HashTable"]:
            t100 = results[struct_name][100][op]
            t1000 = results[struct_name][1000][op]
            t10000 = results[struct_name][10000][op]
            out_lines.append(
                f"{op.capitalize():<10} | {struct_name:<18} | {t100:<14.6f} | {t1000:<16.6f} | {t10000:<17.6f}"
            )
        out_lines.append("-" * 82)

    out_lines.append("\nPERBANDINGAN STRUKTUR DATA TERPILIH (BAB 5.2 - n = 10.000)")
    out_lines.append("-" * 82)
    out_lines.append(f"{'Operasi/Fitur':<34} | {'Struktur Awal':<20} | {'Alternatif':<25}")
    out_lines.append("-" * 82)
    for cmp in comparisons:
        awal_str = f"{cmp['awal']} ({cmp['t_awal']:.6f}s)"
        alt_str = f"{cmp['alternatif']} ({cmp['t_alt']:.6f}s)"
        ratio = cmp["t_alt"] / cmp["t_awal"] if cmp["t_awal"] > 0 else 0
        out_lines.append(f"{cmp['operasi']:<34} | {awal_str:<20} | {alt_str:<25}")
        out_lines.append(f"   -> Perbandingan kecepatan: Struktur awal ~{ratio:.1f}x lebih cepat")

    # Grafik ASCII untuk Search pada n = 10.000
    chart_search = build_ascii_bar_chart(
        f"GRAFIK PERBANDINGAN WAKTU SEARCH ({SAMPLE_QUERIES} query pada n = 10.000 data):",
        [
            (name, results[name][10000]["search"])
            for name in ["HashTable", "BinarySearchTree", "DynamicArray", "LinkedList"]
        ],
    )
    out_lines.extend(chart_search)

    chart_insert = build_ascii_bar_chart(
        "GRAFIK PERBANDINGAN WAKTU INSERT (n = 10.000 data):",
        [
            (name, results[name][10000]["insert"])
            for name in ["DynamicArray", "LinkedList", "HashTable", "BinarySearchTree"]
        ],
    )
    out_lines.extend(chart_insert)
    out_lines.append("=" * 82)

    report_text = "\n".join(out_lines)
    print(report_text)

    out_file = os.path.join(os.path.dirname(__file__), "hasil_benchmark.txt")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(report_text + "\n")
    print(f"\n[OK] Hasil benchmark disimpan ke: {out_file}")


if __name__ == "__main__":
    main()
