class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)

        def same(i, length):
            return i + length <= n and len(set(s[i:i + length])) == 1
        
        def dfs(i, used):
            if i == n:
                return used
            
            if same(i, 3) and dfs(i + 3, used):
                return True
            
            if not used and same(i, 2) and dfs(i + 2, True):
                return True
            
            return False
        
        return dfs(0, False)
        
