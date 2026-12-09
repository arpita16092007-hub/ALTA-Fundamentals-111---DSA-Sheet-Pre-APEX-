class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Recursive Approach
def inorder_recursive(root):
    result = []
    
    def dfs(node):
        if not node:
            return
        dfs(node.left)          # Traverse Left
        result.append(node.val) # Visit Root
        dfs(node.right)         # Traverse Right
        
    dfs(root)
    return result

# 2. Iterative Approach (using a Stack)
def inorder_iterative(root):
    result = []
    stack = []
    curr = root
    
    while curr or stack:
        # Reach the leftmost node of the current node
        while curr:
            stack.append(curr)
            curr = curr.left
            
        # Backtrack from the empty subtree and visit the node at the top of the stack
        curr = stack.pop()
        result.append(curr.val)
        
        # Move to the right subtree
        curr = curr.right
        
    return result

# --- Example Usage ---
# Constructing the following binary tree:
#        1
#       / \
#      2   3
#     / \
#    4   5

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print("Recursive Inorder Traversal:", inorder_recursive(root))
print("Iterative Inorder Traversal:", inorder_iterative(root))
