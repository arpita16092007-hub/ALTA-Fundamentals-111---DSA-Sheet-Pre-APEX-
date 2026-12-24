def longest_common_substring(s1: str, s2: str) -> tuple[int, str]:
  m, n = len(s1), len(s2)
  # Create a DP table initialized with 0s
  dp = [[0] * (n + 1) for _ in range(m + 1)]

  max_len = 0
  end_index = 0  # Tracks the ending index of the substring in s1

  for i in range(1, m + 1):
    for j in range(1, n + 1):
      if s1[i - 1] == s2[j - 1]:
        dp[i][j] = dp[i - 1][j - 1] + 1
        if dp[i][j] > max_len:
          max_len = dp[i][j]
          end_index = i
      else:
        dp[i][j] = 0

  # Slice s1 to extract the actual substring
  substring = s1[end_index - max_len : end_index]
  return max_len, substring


# Example Usage
str1 = "abcdxyz"
str2 = "xyzabcd"
length, sub = longest_common_substring(str1, str2)
print(f"Output: {length} ('{sub}')")
