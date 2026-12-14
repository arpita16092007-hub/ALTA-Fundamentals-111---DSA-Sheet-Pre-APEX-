class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert_bst(root, key):
    # Base case: found the empty spot
    if root is None:
        return Node(key)
    
    # Traverse left or right based on BST property
    if key < root.val:
        root.left = insert_bst(root.left, key)
    elif key > root.val:
        root.right = insert_bst(root.right, key)
        
    return root

# Helper function to print Inorder Traversal (always sorted in a valid BST)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)

# --- Example Usage ---
# Initial BST:
#       4
#      / \
#     2   7
#    / \
#   1   3

root = Node(4)
root.left = Node(2)
root.right = Node(7)
root.left.left = Node(1)
root.left.right = Node(3)

print("Inorder before insertion:", end=" ")
inorder(root)
print()

# Insert value 5
root = insert_bst(root, 5)

print("Inorder after inserting 5:", end=" ")
inorder(root)
print()
