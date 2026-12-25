class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        n = len(s)
        cnt = 0

        res = ['']

        for i in reversed(range(n)):
            if s[i] != '-':
                res += s[i].upper()
                cnt += 1

                if cnt == k:
                    cnt = 0
                    res += '-'
        
        if len(res) > 0 and res[len(res) - 1] == '-':
            res = res[:-1]
        
        return ''.join(res[::-1])
