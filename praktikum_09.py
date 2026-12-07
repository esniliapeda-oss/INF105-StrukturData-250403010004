from custom_queue import LinkedQueue


# Membuat Node Binary Tree
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Membuat Binary Tree
class BinaryTree:
    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # Menghitung tinggi pohon
    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # Menghitung jumlah seluruh node
    def count_nodes(self, node):
        if node is None:
            return 0

        return (1 + self.count_nodes(node.left)
                + self.count_nodes(node.right))

    # Menghitung jumlah node daun
    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (self.count_leaves(node.left)
                + self.count_leaves(node.right))
    
    # =====================================
    # TAMBAHAN TUGAS 2: DFS TRAVERSAL
    # =====================================

    # Preorder (Node - Left - Right)
    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    # Inorder (Left - Node - Right)
    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    # Postorder (Left - Right - Node)
    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    
    # =====================================
    # TUGAS 3: BFS (LEVEL-ORDER)
    # =====================================
    def level_order_traversal(self):
        """Penelusuran BFS menggunakan LinkedQueue."""
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# =====================================
# TUGAS 4: REKONSTRUKSI BINARY TREE
# =====================================

def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari Preorder dan Inorder."""

    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root

# TUGAS: Menghitung total ukuran direktori
def calculate_total_size(node):
  if node is None:
      return 0

  return (
      node.data
      + calculate_total_size(node.left)
      + calculate_total_size(node.right)
  )


# Menjalankan program
if __name__ == "__main__":
    print("\nStruktur Pohon:")
    print("      A")
    print("     / \\")
    print("    B   C")
    print("   / \\   \\")
    print("  D   E   F")

    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    tree.root.right.right = TreeNode('F')

    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Node:", tree.count_nodes(tree.root))
    print("Jumlah Daun:", tree.count_leaves(tree.root))

    # TAMBAHAN: Menampilkan hasil DFS
    print("\n--- HASIL DFS TRAVERSAL ---")

    print("Preorder:",
          tree.preorder_traversal(tree.root))

    print("Inorder:",
          tree.inorder_traversal(tree.root))

    print("Postorder:",
          tree.postorder_traversal(tree.root))
    print("\n--- HASIL BFS ---")
    print("Level Order:", tree.level_order_traversal())
        # =====================================
    # TUGAS 4: REKONSTRUKSI BINARY TREE
    # =====================================

    print("\n--- HASIL REKONSTRUKSI BINARY TREE ---")

    preorder_data = ['A', 'B', 'D', 'E', 'C', 'F']
    inorder_data = ['D', 'B', 'E', 'A', 'C', 'F']

    hasil_root = build_tree_from_traversal(
        preorder_data,
        inorder_data
    )

    hasil_tree = BinaryTree()
    hasil_tree.root = hasil_root

    print("Preorder hasil:",
          hasil_tree.preorder_traversal(hasil_root))

    print("Inorder hasil:",
          hasil_tree.inorder_traversal(hasil_root))

    print("Postorder hasil:",
          hasil_tree.postorder_traversal(hasil_root))

    # STUDI KASUS UKURAN DIREKTORI
    print("\n--- STUDI KASUS UKURAN DIREKTORI ---")

    direktori = BinaryTree(0)

    direktori.root.left = TreeNode(0)
    direktori.root.right = TreeNode(0)

    direktori.root.left.left = TreeNode(2400)
    direktori.root.left.right = TreeNode(600)
    direktori.root.right.right = TreeNode(15000)

    print("Total ukuran direktori:",
          calculate_total_size(direktori.root), "KB")