class Solution:
    def similarRGB(self, color: str) -> str:
        digits = "0123456789abcdef"
        res = "#"
        
        for i in range(1, 7, 2):
            v = int(color[i:i + 2], 16)
            best = 0
            
            for x in range(1, 16):
                if abs(v - 17 * x) < abs(v - 17 * best):
                    best = x
            res += digits[best] * 2
        
        return res
