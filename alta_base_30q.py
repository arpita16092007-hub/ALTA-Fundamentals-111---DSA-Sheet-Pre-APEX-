class Node:
    def __init__(self, value):
        self.value = value
        self.next = None  # Points to the next Node, defaults to None

# 1. Create two Node instances
first_node = Node(10)
second_node = Node(20)

# 2. Manually link the first node's reference to the second
first_node.next = second_node

# 3. Print both values starting from the first node and following the link
print(first_node.value)       # Output: 10
print(first_node.next.value)  # Output: 20
