class CircularQueue:

  def __init__(self, capacity: int):
    self.capacity = capacity
    self.queue = [None] * capacity
    self.front_idx = 0
    self.size = 0

  def isEmpty(self) -> bool:
    return self.size == 0

  def enqueue(self, item) -> bool:
    if self.size == self.capacity:
      return False  # Queue is full
    rear_idx = (self.front_idx + self.size) % self.capacity
    self.queue[rear_idx] = item
    self.size += 1
    return True

  def dequeue(self):
    if self.isEmpty():
      return None  # Queue is empty
    item = self.queue[self.front_idx]
    self.queue[self.front_idx] = None
    self.front_idx = (self.front_idx + 1) % self.capacity
    self.size -= 1
    return item

  def front(self):
    if self.isEmpty():
      return None  # Queue is empty
    return self.queue[self.front_idx]


# Example Usage and Output
cq = CircularQueue(3)
print("Is empty:", cq.isEmpty())  # True
print("Enqueue 10:", cq.enqueue(10))  # True
print("Enqueue 20:", cq.enqueue(20))  # True
print("Enqueue 30:", cq.enqueue(30))  # True
print("Enqueue 40:", cq.enqueue(40))  # False (Full)
print("Front item:", cq.front())  # 10
print("Dequeue:", cq.dequeue())  # 10
print("Enqueue 40:", cq.enqueue(40))  # True (Wraps around to index 0)
print("Front item:", cq.front())  # 20
