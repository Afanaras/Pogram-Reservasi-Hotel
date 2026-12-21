"""
Modul: Binary Search Tree (BST)
Penggunaan di Hotel: Mengindeks dan mencari data kamar berdasarkan ID Kamar.
"""

class BSTNode:
    def __init__(self, key, data=None):
        self.key = key      
        self.data = data      
        self.left = None   
        self.right = None  


class BinarySearchTree:
    """Implementasi Pohon Pencarian Biner (BST)."""
    def __init__(self):
        self.root = None
        self._size = 0

    def is_empty(self) -> bool:
        return self.root is None

    def size(self) -> int:
        return self._size

    # ------------------ INSERT ------------------
    def insert(self, key, data=None):
        """
        Menyisipkan key dan data baru ke dalam BST.
        Kompleksitas: Rata-rata O(log n), Terburuk O(n) jika skewed/miring.
        """
        if self.root is None:
            self.root = BSTNode(key, data)
            self._size += 1
        else:
            self._insert_recursive(self.root, key, data)

    def _insert_recursive(self, current: BSTNode, key, data):
        if key < current.key:
            if current.left is None:
                current.left = BSTNode(key, data)
                self._size += 1
            else:
                self._insert_recursive(current.left, key, data)
        elif key > current.key:
            if current.right is None:
                current.right = BSTNode(key, data)
                self._size += 1
            else:
                self._insert_recursive(current.right, key, data)
        else:
            current.data = data

    # ------------------ SEARCH ------------------
    def search(self, key):
        """
        Mencari data berdasarkan key.
        Kompleksitas: Rata-rata O(log n), Terburuk O(n).
        Mengembalikan data jika ditemukan, None jika tidak.
        """
        return self._search_recursive(self.root, key)

    def _search_recursive(self, current: BSTNode, key):
        if current is None:
            return None
        if key == current.key:
            return current.data
        elif key < current.key:
            return self._search_recursive(current.left, key)
        else:
            return self._search_recursive(current.right, key)

    # ------------------ DELETE ------------------
    def delete(self, key) -> bool:
        """
        Menghapus node dengan key tertentu.
        Menangani 3 kasus: Node daun, Node dengan 1 anak, Node dengan 2 anak.
        Kompleksitas: Rata-rata O(log n), Terburuk O(n).
        """
        initial_size = self._size
        self.root = self._delete_recursive(self.root, key)
        return self._size < initial_size

    def _delete_recursive(self, current: BSTNode, key):
        if current is None:
            return None

        if key < current.key:
            current.left = self._delete_recursive(current.left, key)
        elif key > current.key:
            current.right = self._delete_recursive(current.right, key)
        else:
            self._size -= 1
            # Kasus 1 & 2: Memiliki 0 anak atau 1 anak
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left

            # Kasus 3: Memiliki 2 anak
            # Cari penerus inorder
            successor = self._min_value_node(current.right)
            current.key = successor.key
            current.data = successor.data
            # Hapus successor di kanan
            self._size += 1  # Koreksi ukuran
            current.right = self._delete_recursive(current.right, successor.key)

        return current

    def _min_value_node(self, node: BSTNode) -> BSTNode:
        current = node
        while current.left is not None:
            current = current.left
        return current

    # ------------------ TRAVERSAL ------------------
    def preorder(self) -> list:
        """Kunjungi: Root -> Kiri -> Kanan"""
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node: BSTNode, result: list):
        if node is not None:
            result.append((node.key, node.data))
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)

    def inorder(self) -> list:
        """Kunjungi: Kiri -> Root -> Kanan"""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node: BSTNode, result: list):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append((node.key, node.data))
            self._inorder_recursive(node.right, result)

    def postorder(self) -> list:
        """Kunjungi: Kiri -> Kanan -> Root"""
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node: BSTNode, result: list):
        if node is not None:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append((node.key, node.data))

    # ------------------ VISUALISASI POHON ------------------
    def display_tree(self):
        """Menampilkan struktur visual hierarki pohon di layar terminal."""
        if self.root is None:
            print("[Tree Kosong]")
            return
        print("\n--- VISUALISASI STRUKTUR POHON BST ---")
        self._print_tree_recursive(self.root, prefix="", is_left=False)
        print("--------------------------------------")

    def _print_tree_recursive(self, node: BSTNode, prefix: str, is_left: bool):
        if node is not None:
            connector = "|-- [L] " if is_left else "\\-- [R] "
            if prefix == "":
                connector = "[ROOT] "
            print(f"{prefix}{connector}{node.key} -> {node.data}")
            new_prefix = prefix + ("|   " if is_left else "    ")
            if node.left or node.right:
                if node.left:
                    self._print_tree_recursive(node.left, new_prefix, True)
                else:
                    print(f"{new_prefix}|-- [L] [None]")
                if node.right:
                    self._print_tree_recursive(node.right, new_prefix, False)
                else:
                    print(f"{new_prefix}\\-- [R] [None]")


# --- PENGUJIAN MANDIRI (UNIT TEST SEDERHANA) ---
if __name__ == "__main__":
    print("=== PENGUJIAN BINARY SEARCH TREE (BST) ===")
    bst = BinarySearchTree()

    data_kamar = [
        (205, "Kamar 205 (Deluxe)"),
        (102, "Kamar 102 (Standard)"),
        (301, "Kamar 301 (Suite)"),
        (101, "Kamar 101 (Standard)"),
        (105, "Kamar 105 (Standard)"),
        (250, "Kamar 250 (Deluxe)"),
        (350, "Kamar 350 (Presidential Suite)")
    ]

    print("\n1. Memasukkan (Insert) data kamar ke BST:")
    for key, val in data_kamar:
        bst.insert(key, val)

    bst.display_tree()

    print("\n2. Hasil Tiga Traversal:")
    print("Preorder  (Root-L-R):", [k for k, _ in bst.preorder()])
    print("Inorder   (Ascending):", [k for k, _ in bst.inorder()])
    print("Postorder (L-R-Root):", [k for k, _ in bst.postorder()])

    print("\n3. Pencarian (Search) Kamar ID 250:")
    hasil = bst.search(250)
    print(f"-> Ditemukan: {hasil}")

    print("\n4. Menghapus (Delete) Kamar ID 102 (memiliki 2 anak):")
    bst.delete(102)
    bst.display_tree()
    print("Inorder setelah dihapus:", [k for k, _ in bst.inorder()])
