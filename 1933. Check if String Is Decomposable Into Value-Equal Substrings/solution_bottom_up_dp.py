class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)

        dp = [[False] * 2 for _ in range(n + 1)]
        dp[n][1] = True

        def same(i, length):
            return i + length <= n and len(set(s[i:i + length])) == 1
        
        for i in range(n - 1, -1, -1):
            for used in range(2):
                if same(i, 3) and dp[i + 3][used]:
                    dp[i][used] = True
                elif used == 0 and same(i, 2) and dp[i + 2][1]:
                    dp[i][used] = True
        
        return dp[0][0]
        
