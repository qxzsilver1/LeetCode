class Solution:
    def minTaps(self, n: int, ranges: list[int]) -> int:
        reach = [0] * (n + 1)
        
        for i, r in enumerate(ranges):
            left = max(0, i - r)
            reach[left] = max(reach[left], min(n, i + r))

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(n):
            if dp[i] == float('inf'):
                continue
            for j in range(i + 1, reach[i] + 1):
                dp[j] = min(dp[j], dp[i] + 1)

        return -1 if dp[n] == float('inf') else dp[n]
