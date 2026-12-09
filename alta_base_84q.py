from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def insert_level_order(root: TreeNode, val: int) -> TreeNode:
    new_node = TreeNode(val)
    if not root:
        return new_node

    queue = deque([root])
    while queue:
        current = queue.popleft()

        if not current.left:
            current.left = new_node
            return root
        queue.append(current.left)

        if not current.right:
            current.right = new_node
            return root
        queue.append(current.right)

    return root

def print_level_order(root: TreeNode) -> list:
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

# Build initial tree:
#       10
#      /  \
#    11    9
#   /     / \
#  7     15  8
root = TreeNode(10)
root.left = TreeNode(11)
root.right = TreeNode(9)
root.left.left = TreeNode(7)
root.right.left = TreeNode(15)
root.right.right = TreeNode(8)

print("Before insertion:", print_level_order(root))

root = insert_level_order(root, 12)

print("After inserting 12:", print_level_order(root))
