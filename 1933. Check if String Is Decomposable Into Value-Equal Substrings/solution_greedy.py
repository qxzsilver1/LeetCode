class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)

        i = 0

        used_two = False

        while i < n:
            if i + 2 < n and s[i] == s[i + 1] == s[i + 2]:
                i += 3
            elif not used_two and i + 1 < n and s[i] == s[i + 1]:
                used_two = True
                i += 2
            else:
                return False
        
        return used_two
        
