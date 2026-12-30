def xor_1_to_n(n: int) -> int:
    rem = n % 4
    if rem == 0:
        return n
    elif rem == 1:
        return 1
    elif rem == 2:
        return n + 1
    else:  # rem == 3
        return 0

#example usage
if __name__ == "__main__":
    n = int(input("Enter N: "))
    print(xor_1_to_n(n))
