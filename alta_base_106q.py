n = 12
k = 2

left_shifted = n << k
right_shifted = n >> k

print(f"Original:      {n} (Binary: {bin(n)})")
print(f"Left Shift:    {left_shifted} (Binary: {bin(left_shifted)})")
print(f"Right Shift:   {right_shifted} (Binary: {bin(right_shifted)})")
