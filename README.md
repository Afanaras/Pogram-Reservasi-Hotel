# Sistem Manajemen Reservasi Hotel (Kasus 6)

Aplikasi berbasis **Command Line Interface (CLI)** menggunakan **Python (Object-Oriented Programming)** untuk memenuhi Proyek Ujian Akhir Semester (UAS) Mata Kuliah **Struktur Data (PIF251315)**, Program Studi Teknik Informatika, Fakultas Sains dan Teknologi, UIN Sultan Syarif Kasim Riau.

Seluruh struktur data inti (**Dynamic Array, Linked List, Stack, Queue, Binary Search Tree, Hash Table, dan Graph**) diimplementasikan secara mandiri dari nol (*from scratch*) tanpa menggunakan struktur data bawaan sebagai pengganti implementasi inti, serta terintegrasi langsung ke fitur operasional reservasi hotel.

---

## Identitas Kelompok

- **Nomor / Nama Kelompok**: Kelompok 6 (`[Isi Nama Kelompok]`)
- **Ketua Kelompok**: `[Nama Ketua]` (`[NIM]`)
- **Anggota 1**: `[Nama Anggota 1]` (`[NIM]`)
- **Anggota 2**: `[Nama Anggota 2]` (`[NIM]`)
- **Anggota 3**: `[Nama Anggota 3]` (`[NIM]`)
- **Anggota 4**: `[Nama Anggota 4]` (`[NIM]`)

---

## Struktur Data yang Diimplementasikan & Perannya

| No | Struktur Data | File Implementasi | Penggunaan pada Fitur Aplikasi |
|:--:|:---|:---|:---|
| 1 | **Dynamic Array** | `src/structures/dynamic_array.py` | Menyimpan inventaris seluruh data kamar hotel dengan *auto-resizing*. |
| 2 | **Linked List** | `src/structures/linked_list.py` | Menyimpan riwayat kronologis reservasi & transaksi pembayaran tamu. |
| 3 | **Stack (LIFO)** | `src/structures/stack.py` | Menyimpan riwayat aksi perubahan untuk fitur **Undo** (*rollback* aksi terakhir). |
| 4 | **Queue (FIFO)** | `src/structures/queue.py` | Mengelola antrean tamu untuk proses *check-in* di resepsionis. |
| 5 | **Binary Search Tree (BST)** | `src/structures/bst.py` | Indeks & pencarian cepat kamar berdasarkan `ID Kamar`, plus traversal *Preorder, Inorder, Postorder*. |
| 6 | **Hash Table** | `src/structures/hash_table.py` | Pencarian profil tamu berdasarkan `ID Tamu` (*Polynomial Rolling Hash*, *Separate Chaining*, *Load Factor*, & *Auto-Resizing*). |
| 7 | **Graph (Adjacency List)** | `src/structures/graph.py` | Memetakan keterhubungan antar-area/fasilitas hotel beserta penelusuran **BFS** & **DFS** dan pencarian rute. |

---

## Struktur Folder Proyek

```text
Program Reservasi Hotel/
├── benchmark/
│   ├── __init__.py
│   ├── benchmark_runner.py     # Pengujian waktu eksekusi 100, 1.000, & 10.000 data
│   ├── generate_data.py        # Generator dataset simulasi fiktif
│   └── hasil_benchmark.txt     # Output tabel & grafik ASCII hasil pengukuran
├── data/
│   └── sample_100.json         # Dataset simulasi utama (100 record)
├── docs/
│   └── TEMPLATE_LAPORAN_UAS.md # Draf materi laporan akhir (BAB I - VI + Lampiran)
├── laporan/
│   └── TEMPLATE_LAPORAN_UAS.docx # Template laporan siap edit di Microsoft Word
├── src/
│   ├── models/                 # Entitas OOP (Guest, Room, Reservation, Transaction, Area)
│   ├── services/               # Logika bisnis terintegrasi (HotelManager)
│   ├── structures/             # 7 Struktur data inti manual
│   └── ui/                     # Antarmuka Menu CLI interaktif & validasi input
├── .gitignore
├── main.py                     # Entry point menjalankan aplikasi CLI
└── README.md
```

---

## Kebutuhan Perangkat & Lingkungan

- **Bahasa Pemrograman**: Python 3.10 atau lebih baru (diuji pada Python 3.14.0).
- **Dependensi Eksternal**: Tidak ada (hanya menggunakan modul standar Python: `json`, `os`, `sys`, `random`, `time`, `platform`).
- **Sistem Operasi**: Windows / Linux / macOS melalui terminal.

---

## Cara Menjalankan Program

1. **Clone atau masuk ke direktori proyek**:
   ```bash
   cd "Program Reservasi Hotel"
   ```

2. **Menjalankan Aplikasi Utama (Menu CLI Interaktif)**:
   ```bash
   python main.py
   ```
   > **Tips Demonstrasi**: Untuk memuat dataset simulasi **100 record** (`data/sample_100.json`) ke dalam aplikasi, pilih **Menu 7** $\rightarrow$ **4**.

3. **Menjalankan Pengujian Mandiri per Struktur Data (Opsional)**:
   ```bash
   python src/structures/stack.py
   python src/structures/queue.py
   python src/structures/linked_list.py
   python src/structures/dynamic_array.py
   python src/structures/bst.py
   python src/structures/hash_table.py
   python src/structures/graph.py
   ```

4. **Membuat Ulang Dataset Simulasi 100 Record**:
   ```bash
   python benchmark/generate_data.py
   ```

5. **Menjalankan Pengukuran Kinerja (Benchmark 100, 1.000, dan 10.000 Data)**:
   ```bash
   python benchmark/benchmark_runner.py
   ```
   Hasil pengukuran otomatis ditampilkan di terminal dan disimpan ke `benchmark/hasil_benchmark.txt`.
