class Solution:
    def toHexspeak(self, num: str) -> str:
        res = []

        for c in format(int(num), 'X'):
            if c == '0':
                res.append('O')
            elif c == '1':
                res.append('I')
            elif c.isdigit():
                return 'ERROR'
            else:
                res.append(c)
        
        return ''.join(res)
