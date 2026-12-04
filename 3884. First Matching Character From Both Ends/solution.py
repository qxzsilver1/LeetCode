class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        i = 0
        while i < n // 2:
            if s[i] == s[n - i - 1]:
                return i
            i += 1
        
        if n % 2 == 1:
            return i
        else:
            return -1
