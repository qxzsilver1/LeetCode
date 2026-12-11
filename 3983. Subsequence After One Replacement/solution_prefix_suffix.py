class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False
        
        suffix = [-1] * (n + 1)
        suffix[n] = m
        j = m - 1

        for i in range(n - 1, 0, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            
            if j < 0:
                break
            suffix[i] = j
            j -= 1
        
        prefix = -1

        for i in range(n):
            if suffix[i + 1] - prefix >= 2:
                return True
            prefix += 1

            while prefix < m and t[prefix] != s[i]:
                prefix += 1
            
            if prefix >= m:
                break
        
        return False
