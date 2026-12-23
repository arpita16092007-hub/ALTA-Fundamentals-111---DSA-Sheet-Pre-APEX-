class Solution:
    def cutRod(self, price):
        n = len(price)
        # dp[i] stores the maximum revenue for a rod of length i
        dp = [0] * (n + 1)
        
        # Build the dp table bottom-up
        for i in range(1, n + 1):
            max_val = 0
            for j in range(1, i + 1):
                max_val = max(max_val, price[j - 1] + dp[i - j])
            dp[i] = max_val
            
        return dp[n]
