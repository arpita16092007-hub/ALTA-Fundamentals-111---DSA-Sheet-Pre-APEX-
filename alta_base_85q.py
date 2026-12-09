class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# 1. Recursive Preorder Traversal
def preorder_recursive(root):
    result = []
    
    def dfs(node):
        if not node:
            return
        result.append(node.val)  # Root
        dfs(node.left)           # Left
        dfs(node.right)          # Right
        
    dfs(root)
    return result

# 2. Iterative Preorder Traversal (Using Stack)
def preorder_iterative(root):
    if not root:
        return []
        
    result = []
    stack = [root]
    
    while stack:
        curr = stack.pop()
        result.append(curr.val)  # Root
        
        # Push right child first so left child is popped and processed first
        if curr.right:
            stack.append(curr.right)
        if curr.left:
            stack.append(curr.left)
            
    return result

# --- Driver Code ---
if __name__ == "__main__":
    # Constructing the following binary tree:
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print("Recursive Preorder Output:", preorder_recursive(root))
    print("Iterative Preorder Output:", preorder_iterative(root))
