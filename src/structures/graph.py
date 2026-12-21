"""
Modul: Graph (Graf) - Representasi Adjacency List
Penggunaan di Hotel: Peta keterhubungan fasilitas/area hotel dan penelusuran rute tamu.
"""

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from src.structures.queue import Queue
from src.structures.stack import Stack


class Graph:
    """Implementasi Graph dengan Representasi Adjacency List."""
    def __init__(self, is_directed: bool = False, is_weighted: bool = True):
        self.is_directed = is_directed   
        self.is_weighted = is_weighted 
        self.adj_list = {}            

    def add_vertex(self, vertex: str):
        """Menambahkan simpul."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u: str, v: str, weight: int = 1):
        """
        Menghubungkan dua area u dan v.
        Kompleksitas: O(1)
        """
        self.add_vertex(u)
        self.add_vertex(v)

        edge_u = (v, weight) if self.is_weighted else (v, 1)
        self.adj_list[u].append(edge_u)

        if not self.is_directed:
            edge_v = (u, weight) if self.is_weighted else (u, 1)
            self.adj_list[v].append(edge_v)

    def display_adjacency_list(self):
        """Menampilkan tabel Adjacency List"""
        print("\n" + "="*60)
        tipe_arah = "Berarah (Directed)" if self.is_directed else "Tidak Berarah (Undirected)"
        tipe_bobot = "Berbobot (Weighted/Meter)" if self.is_weighted else "Tidak Berbobot"
        print(f"PETA KETERHUBUNGAN AREA HOTEL (Graph {tipe_arah}, {tipe_bobot})")
        print("="*60)
        print(f"{'Simpul (Area)':<22} | {'Daftar Tetangga (Adjacency List)':<35}")
        print("-" * 60)
        for vertex, neighbors in self.adj_list.items():
            if not neighbors:
                print(f"{vertex:<22} | (Tidak ada koneksi)")
            else:
                neighbor_str = ", ".join([f"{n} ({w}m)" if self.is_weighted else f"{n}" for n, w in neighbors])
                print(f"{vertex:<22} | {neighbor_str}")
        print("="*60)

    # ------------------ BFS (BREADTH-FIRST SEARCH) ------------------
    def bfs(self, start_vertex: str) -> list:
        """
        Penelusuran Melebar (BFS) dari simpul awal.
        Menggunakan struktur data Queue (FIFO) buatan sendiri.
        Kompleksitas: O(V + E)
        """
        if start_vertex not in self.adj_list:
            return []

        visited = set()
        traversal_order = []
        queue = Queue()

        # Enqueue simpul awal
        queue.enqueue(start_vertex)
        visited.add(start_vertex)

        while not queue.is_empty():
            current = queue.dequeue()
            traversal_order.append(current)

            # Kunjungi seluruh tetangga yang belum pernah dikunjungi
            for neighbor, _ in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return traversal_order

    # ------------------ DFS (DEPTH-FIRST SEARCH) ------------------
    def dfs(self, start_vertex: str) -> list:
        """
        Penelusuran Mendalam (DFS) dari simpul awal.
        Kompleksitas: O(V + E)
        """
        if start_vertex not in self.adj_list:
            return []

        visited = set()
        traversal_order = []
        self._dfs_recursive(start_vertex, visited, traversal_order)
        return traversal_order

    def _dfs_recursive(self, current: str, visited: set, order: list):
        visited.add(current)
        order.append(current)

        for neighbor, _ in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, order)

    def find_route(self, start_vertex: str, destination: str):
        """Mencari jalur perjalanan dari area start ke destination menggunakan BFS."""
        if start_vertex not in self.adj_list or destination not in self.adj_list:
            return None

        visited = {start_vertex}
        queue = Queue()
        # Queue menyimpan tuple: (current_node, [path_so_far], total_distance)
        queue.enqueue((start_vertex, [start_vertex], 0))

        while not queue.is_empty():
            curr, path, dist = queue.dequeue()

            if curr == destination:
                return path, dist

            for neighbor, weight in self.adj_list[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue((neighbor, path + [neighbor], dist + weight))

        return None


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN GRAPH KETERHUBUNGAN FASILITAS HOTEL ===")
    hotel_map = Graph(is_directed=False, is_weighted=True)

    # Tambahkan koneksi antar-area hotel beserta jarak tempuh dalam meter
    hotel_map.add_edge("Lobby Resepsionis", "Restoran Utama", weight=25)
    hotel_map.add_edge("Lobby Resepsionis", "Lift Lantai 1", weight=15)
    hotel_map.add_edge("Lift Lantai 1", "Lorong Kamar 101-110", weight=10)
    hotel_map.add_edge("Lift Lantai 1", "Pusat Kebugaran / Gym", weight=40)
    hotel_map.add_edge("Restoran Utama", "Kolam Renang Outdoor", weight=30)
    hotel_map.add_edge("Kolam Renang Outdoor", "Spa & Sauna", weight=20)
    hotel_map.add_edge("Lift Lantai 1", "Ballroom Acara", weight=50)

    # Tampilkan tabel Adjacency List
    hotel_map.display_adjacency_list()

    # Traversal BFS
    start_point = "Lobby Resepsionis"
    bfs_result = hotel_map.bfs(start_point)
    print(f"\n1. Hasil Traversal BFS (Mulai dari '{start_point}'):")
    print(" -> ".join(bfs_result))

    # Traversal DFS
    dfs_result = hotel_map.dfs(start_point)
    print(f"\n2. Hasil Traversal DFS (Mulai dari '{start_point}'):")
    print(" -> ".join(dfs_result))

    # Navigasi Rute
    tujuan = "Spa & Sauna"
    print(f"\n3. Simulasi Navigasi Tamu: Rute dari '{start_point}' menuju '{tujuan}':")
    route_result = hotel_map.find_route(start_point, tujuan)
    if route_result:
        path, distance = route_result
        print(f"   Jalur : {' -> '.join(path)}")
        print(f"   Jarak : {distance} meter")
