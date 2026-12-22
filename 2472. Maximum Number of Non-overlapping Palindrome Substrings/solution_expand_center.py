class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        n = len(s)
        dp = [0] * (n + 1)

        def expand(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 >= k:
                    dp[r + 1] = max(dp[r + 1], dp[l] + 1)
                    break
                l -= 1
                r += 1

        for mid in range(n):
            dp[mid + 1] = max(dp[mid + 1], dp[mid])
            expand(mid, mid)
            expand(mid - 1, mid)

        return dp[n]
