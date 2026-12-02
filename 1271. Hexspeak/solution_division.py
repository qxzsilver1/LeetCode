class Solution:
    def toHexspeak(self, num: str) -> str:
        n = int(num)
        res = []
        
        while n > 0:
            d = n % 16
            if d == 0:
                res.append('O')
            elif d == 1:
                res.append('I')
            elif d >= 10:
                res.append(chr(ord('A') + d - 10))
            else:
                return 'ERROR'
            n //= 16
        
        return ''.join(reversed(res))
