class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def postorder_recursive(root: TreeNode) -> list[int]:
    result = []
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        dfs(node.right)
        result.append(node.val)
    dfs(root)
    return result

def postorder_two_stacks(root: TreeNode) -> list[int]:
    if not root:
        return []
    stack1, stack2 = [root], []
    while stack1:
        node = stack1.pop()
        stack2.append(node.val)
        if node.left:
            stack1.append(node.left)
        if node.right:
            stack1.append(node.right)
    return stack2[::-1]

def postorder_one_stack(root: TreeNode) -> list[int]:
    result, stack = [], []
    curr, last_visited = root, None
    while curr or stack:
        if curr:
            stack.append(curr)
            curr = curr.left
        else:
            peek_node = stack[-1]
            if peek_node.right and last_visited != peek_node.right:
                curr = peek_node.right
            else:
                result.append(peek_node.val)
                last_visited = stack.pop()
    return result

# Build the sample tree
root = TreeNode(1)
root.left = TreeNode(2, TreeNode(4), TreeNode(5))
root.right = TreeNode(3, None, TreeNode(6))

print("Recursive: ", postorder_recursive(root))
print("Two Stacks:", postorder_two_stacks(root))
print("One Stack: ", postorder_one_stack(root))
