class CircularQueue:
    def __init__(self, k: int):
        self.capacity = k
        self.queue = [None] * k
        self.front_idx = 0
        self.rear_idx = -1
        self.size = 0

    def enqueue(self, value: int) -> bool:
        if self.is_full():
            return False
        self.rear_idx = (self.rear_idx + 1) % self.capacity
        self.queue[self.rear_idx] = value
        self.size += 1
        return True

    def dequeue(self) -> bool:
        if self.is_empty():
            return False
        self.queue[self.front_idx] = None
        self.front_idx = (self.front_idx + 1) % self.capacity
        self.size -= 1
        return True

    def front(self) -> int:
        if self.is_empty():
            return -1
        return self.queue[self.front_idx]

    def rear(self) -> int:
        if self.is_empty():
            return -1
        return self.queue[self.rear_idx]

    def is_empty(self) -> bool:
        return self.size == 0

    def is_full(self) -> bool:
        return self.size == self.capacity

# --- Driver Code ---
if __name__ == "__main__":
    cq = CircularQueue(3)

    print("Is empty initially?:", cq.is_empty())
    print("Enqueue 10:", cq.enqueue(10))
    print("Enqueue 20:", cq.enqueue(20))
    print("Enqueue 30:", cq.enqueue(30))
    print("Enqueue 40 (when full):", cq.enqueue(40))
    print("Is full now?:", cq.is_full())
    print("Front element:", cq.front())
    print("Rear element:", cq.rear())
    print("Dequeue:", cq.dequeue())
    print("Enqueue 40 (wraps around):", cq.enqueue(40))
    print("New Front element:", cq.front())
    print("New Rear element:", cq.rear())
