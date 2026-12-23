def has_subset_sum(nums: list[int], target: int) -> bool:
    # Base case: a sum of 0 is always possible (using an empty subset)
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        # Iterate backwards to avoid reusing the same element multiple times
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True

    return dp[target]


# Example usage:
arr = [3, 34, 4, 12, 5, 2]
target_sum = 9
print(has_subset_sum(arr, target_sum))  # Output: True (4 + 5 = 9)
