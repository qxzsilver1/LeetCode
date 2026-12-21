class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)

        l = 0

        twos = 0

        while l < n:
            r = l

            while r < n and s[r] == s[l]:
                r += 1
            
            curr_len = r - l

            if curr_len % 3 == 1:
                return False
            
            if curr_len % 3 == 2:
                twos += 1
            
            l = r    
        
        return twos == 1
        
