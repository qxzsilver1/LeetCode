class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(t)

        if len(s) > m:
            return False
        
        a, b = -1, -1

        for c in s:
            new_b = t.find(c, b + 1)
            b = min(a + 1, m if new_b == -1 else new_b)

            new_a = t.find(c, a + 1)
            a = m if new_a == -1 else new_a

            if b >= m:
                return False
        
        return True
