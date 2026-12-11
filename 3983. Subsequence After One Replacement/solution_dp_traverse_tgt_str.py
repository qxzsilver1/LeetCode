class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        if n > len(t):
            return False
        
        a, b = 0, 0

        for c in t:
            b = max(a + 1, b + 1 if b < n and c == s[b] else b)

            if a < n and c == s[a]:
                a += 1
        
        return b >= n
