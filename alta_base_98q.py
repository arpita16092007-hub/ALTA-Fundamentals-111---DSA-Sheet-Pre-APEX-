def knapsack(weights, values, capacity):
    # dp[w] stores the maximum value achievable with capacity w
    dp = [0] * (capacity + 1)
    n = len(weights)
    
    for i in range(n):
        # Iterate backwards so each item is used at most once
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], values[i] + dp[w - weights[i]])
            
    return dp[capacity]

# Example Usage
weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
capacity = 7

max_value = knapsack(weights, values, capacity)
print(f"Maximum value achievable: {max_value}")
