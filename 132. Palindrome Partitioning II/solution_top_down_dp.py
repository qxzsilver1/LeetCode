class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        isPal = [[None] * n for _ in range(n)]
        dp = [-1] * n

        def isPalindrome(l, r):
            if l >= r:
                return True
            if isPal[l][r] is not None:
                return isPal[l][r]
            isPal[l][r] = s[l] == s[r] and isPalindrome(l + 1, r - 1)
            return isPal[l][r]

        def dfs(i):
            if i == n:
                return 0
            if dp[i] != -1:
                return dp[i]

            res = n
            for j in range(i, n):
                if isPalindrome(i, j):
                    res = min(res, 1 + dfs(j + 1))
            dp[i] = res
            return res

        return dfs(0) - 1
