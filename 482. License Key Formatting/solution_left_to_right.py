class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        n = len(s)
        cnt = 0

        res = []
        i = 0

        total_chars = sum(1 for c in s if c != '-')
        size_of_first_group = total_chars % k

        if size_of_first_group == 0:
            size_of_first_group = k
        
        while i < n:
            if cnt == size_of_first_group:
                cnt = 0
                break
            
            if s[i] != '-':
                cnt += 1
                res.append(s[i].upper())
            
            i += 1
        
        if i >= n:
            return ''.join(res)
        
        res.append('-')

        while i < n:
            if s[i] != '-':
                if cnt == k:
                    res.append('-')
                    cnt = 0
                
                res.append(s[i].upper())
                cnt += 1
            
            i += 1

        return ''.join(res)
