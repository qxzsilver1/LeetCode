class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        n = len(s)
        dp = [-1] * n

        def isPalindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def dfs(i):
            if i == n:
                return 0
            if dp[i] != -1:
                return dp[i]

            res = dfs(i + 1)
            for j in range(i + k - 1, n):
                if isPalindrome(i, j):
                    res = max(res, 1 + dfs(j + 1))
            dp[i] = res
            return res

        return dfs(0)
