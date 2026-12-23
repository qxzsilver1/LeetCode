class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        n = len(s)

        res = 0
        total = 0

        for i in range(n):
            c = ord(s[i]) - ord('a')
            total += i - last[c]
            res += total
            last[c] = i
        
        return res
