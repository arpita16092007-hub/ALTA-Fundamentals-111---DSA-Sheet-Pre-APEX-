import time

# 1. Plain Recursion (Basic Recursion)
def fib_recursive(n: int) -> int:
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# 2. Top-Down Dynamic Programming (Memoization)
def fib_memoization(n: int, memo: dict = None) -> int:
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    
    memo[n] = fib_memoization(n - 1, memo) + fib_memoization(n - 2, memo)
    return memo[n]


# 3. Bottom-Up Dynamic Programming (Tabulation)
def fib_tabulation(n: int) -> int:
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        
    return dp[n]


# --- Benchmarking & Comparison ---
if __name__ == "__main__":
    N = 35  # Kept at 35 so plain recursion finishes in a reasonable time

    # Measure Plain Recursion
    start = time.perf_counter()
    res_rec = fib_recursive(N)
    time_rec = time.perf_counter() - start

    # Measure Top-Down Memoization
    start = time.perf_counter()
    res_memo = fib_memoization(N)
    time_memo = time.perf_counter() - start

    # Measure Bottom-Up Tabulation
    start = time.perf_counter()
    res_tab = fib_tabulation(N)
    time_tab = time.perf_counter() - start

    print(f"Computing Fibonacci({N}):")
    print(f"1. Plain Recursion : {res_rec} | Time: {time_rec:.6f}s")
    print(f"2. Memoization     : {res_memo} | Time: {time_memo:.6f}s")
    print(f"3. Tabulation      : {res_tab} | Time: {time_tab:.6f}s")
