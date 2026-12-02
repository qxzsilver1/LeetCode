class Solution:
    def similarRGB(self, color: str) -> str:
        digits = "0123456789abcdef"
        res = "#"
        
        for i in range(1, 7, 2):
            v = int(color[i:i + 2], 16)
            d = v // 16
            best = d
            
            for x in range(max(0, d - 1), min(15, d + 1) + 1):
                if abs(v - 17 * x) < abs(v - 17 * best):
                    best = x
            res += digits[best] * 2
        
        return res
