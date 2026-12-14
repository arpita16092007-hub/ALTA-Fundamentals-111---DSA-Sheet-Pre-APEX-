class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Iterative Approach (Optimal Space: O(1))
def search_bst_iterative(root, target):
    curr = root
    while curr:
        if curr.val == target:
            return True
        elif target < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return False

# 2. Recursive Approach (Space: O(H))
def search_bst_recursive(root, target):
    if not root:
        return False
    if root.val == target:
        return True
    if target < root.val:
        return search_bst_recursive(root.left, target)
    return search_bst_recursive(root.right, target)

# --- Example Usage & Output ---
# Constructing the following BST:
#        8
#       / \
#      3   10
#     / \    \
#    1   6    14

root = TreeNode(8)
root.left = TreeNode(3)
root.right = TreeNode(10)
root.left.left = TreeNode(1)
root.left.right = TreeNode(6)
root.right.right = TreeNode(14)

print("Search 6 (Iterative):", search_bst_iterative(root, 6))
print("Search 7 (Iterative):", search_bst_iterative(root, 7))
print("Search 14 (Recursive):", search_bst_recursive(root, 14))
