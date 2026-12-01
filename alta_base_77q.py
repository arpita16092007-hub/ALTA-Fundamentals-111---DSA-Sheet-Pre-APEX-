class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def array_to_linked_list(arr):
    dummy = ListNode()
    current = dummy
    for val in arr:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def linked_list_to_array(head):
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

def print_linked_list(head):
    nodes = []
    current = head
    while current:
        nodes.append(str(current.val))
        current = current.next
    print(" -> ".join(nodes) if nodes else "None")

# --- Example Usage ---
original_array = [10, 20, 30, 40, 50]
print("Original Array:     ", original_array)

# 1. Build linked list from array
head = array_to_linked_list(original_array)
print("Built Linked List:  ", end=" ")
print_linked_list(head)

# 2. Convert linked list back to array
converted_array = linked_list_to_array(head)
print("Converted Array:    ", converted_array)

# 3. Edge case: Empty input
empty_head = array_to_linked_list([])
print("\nEmpty Linked List:  ", end=" ")
print_linked_list(empty_head)
print("Empty Array:        ", linked_list_to_array(empty_head))
