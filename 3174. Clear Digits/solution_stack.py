class Solution:
    def clearDigits(self, s: str) -> str:
        res = []

        delete_cnt = 0

        def isADigit(c):
            return ord('0') <= ord(c) <= ord('9')

        for i in range(len(s)):
            if isADigit(s[i]):
                res.pop()
            else:
                res.append(s[i])
        
        return ''.join(res)
