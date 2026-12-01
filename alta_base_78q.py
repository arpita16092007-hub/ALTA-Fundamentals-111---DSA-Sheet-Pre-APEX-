class FixedStack:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1

    def push(self, item) -> None:
        if self.top == self.capacity - 1:
            raise OverflowError("Stack Overflow: cannot push to a full stack")
        self.top += 1
        self.stack[self.top] = item

    def pop(self):
        if self.isEmpty():
            raise IndexError("Stack Underflow: cannot pop from an empty stack")
        item = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return item

    def peek(self):
        if self.isEmpty():
            raise IndexError("Stack is empty: nothing to peek")
        return self.stack[self.top]

    def isEmpty(self) -> bool:
        return self.top == -1


if __name__ == "__main__":
    s = FixedStack(3)
    print("Is empty?", s.isEmpty())

    s.push(10)
    s.push(20)
    s.push(30)
    print("Top element (peek):", s.peek())

    try:
        s.push(40)
    except OverflowError as e:
        print("Error:", e)

    print("Popped:", s.pop())
    print("Popped:", s.pop())
    print("Is empty?", s.isEmpty())
    print("Popped:", s.pop())

    try:
        s.pop()
    except IndexError as e:
        print("Error:", e)
