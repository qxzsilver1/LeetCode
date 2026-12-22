class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        dp = [i for i in range(n + 1)]

        def expand(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                dp[r + 1] = min(dp[r + 1], dp[l] + 1)
                l -= 1
                r += 1

        for mid in range(n):
            expand(mid, mid)
            expand(mid - 1, mid)

        return dp[n] - 1
