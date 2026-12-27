def min_cost_path(grid):
    if not grid or not grid[0]:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    # Create a DP table of the same size
    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = grid[0][0]
    # Fill first column
    for i in range(1, rows):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    # Fill first row
    for j in range(1, cols):
        dp[0][j] = dp[0][j - 1] + grid[0][j]
    # Fill the rest of the table
    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = grid[i][j] + min(
                dp[i - 1][j],      # Down
                dp[i][j - 1],      # Right
                dp[i - 1][j - 1]   # Diagonal
            )
    return dp[rows - 1][cols - 1]
# Example usage:
cost_grid = [
    [1, 3, 5]
]
print(min_cost_path(cost_grid))  
