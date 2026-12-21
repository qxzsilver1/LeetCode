class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)

        dp = [[None] * 2 for _ in range(n)]

        def same(i, length):
            return i + length <= n and len(set(s[i:i + length])) == 1
        
        def dfs(i, used):
            if i == n:
                return used == 1
            
            if dp[i][used] is not None:
                return dp[i][used]
            
            res = False
            
            if same(i, 3) and dfs(i + 3, used):
                res = True
            elif used == 0 and same(i, 2) and dfs(i + 2, 1):
                res = True
            
            dp[i][used] = res
            return res
        
        return dfs(0, 0)
        
