def insert_at_bottom(stack: list, item: int) -> None:
  # Base case: stack is empty, so place the item at the bottom
  if not stack:
    stack.append(item)
    return

  # Hold the current top element on the call stack
  top = stack.pop()

  # Recursively work down to the bottom
  insert_at_bottom(stack, item)

  # Restore the held element on top
  stack.append(top)


def reverse_stack(stack: list) -> None:
  # Base case: an empty stack is already reversed
  if not stack:
    return

  # Remove the top element and hold it in the current call frame
  top = stack.pop()

  # Reverse the remaining stack
  reverse_stack(stack)

  # Place the held element at the bottom of the reversed stack
  insert_at_bottom(stack, top)


# Example usage:
s = [1, 2, 3, 4]  # 4 is at the top
reverse_stack(s)
print(s)  # Output: [4, 3, 2, 1] (1 is now at the top)
