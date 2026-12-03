class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self) -> bool:
        """Returns True if the stack has no elements."""
        return self.top is None

    def push(self, data) -> None:
        """Inserts a new element at the top of the stack in O(1) time."""
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        """Removes and returns the top element. Raises IndexError if empty."""
        if self.isEmpty():
            raise IndexError("Stack Underflow: Cannot pop from an empty stack.")
        popped_data = self.top.data
        self.top = self.top.next
        return popped_data

    def peek(self):
        """Returns the top element without removing it. Raises IndexError if empty."""
        if self.isEmpty():
            raise IndexError("Stack is empty: Nothing to peek.")
        return self.top.data


# Example Usage
if __name__ == "__main__":
    stack = Stack()
    print("Is empty?", stack.isEmpty())  # True

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("Top element (peek):", stack.peek())  # 30
    print("Popped element:", stack.pop())       # 30
    print("New top (peek):", stack.peek())      # 20
    print("Is empty?", stack.isEmpty())         # False
