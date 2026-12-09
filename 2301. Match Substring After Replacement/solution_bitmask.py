class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        allowed = [1 << i for i in range(62)]

        def mapCharToIndex(c):
            if '0' <= c <= '9':
                return ord(c) - ord('0')
            
            if 'A' <= c <= 'Z':
                return ord(c) - ord('A') + 10
            
            return ord(c) - ord('a') + 36

        for a, b in mappings:
            allowed[mapCharToIndex(a)] |= 1 << mapCharToIndex(b)
        
        for i in range(n - m + 1):
            for j in range(m):
                if not (allowed[mapCharToIndex(sub[j])] & (1 << mapCharToIndex(s[i + j]))):
                    break
                
                if j == m - 1:
                    return True

        return False
