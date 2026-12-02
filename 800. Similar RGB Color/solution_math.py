class Solution:
    def similarRGB(self, color: str) -> str:
        digits = "0123456789abcdef"
        res = "#"
        
        for i in range(1, 7, 2):
            x = (int(color[i:i + 2], 16) + 8) // 17
            res += digits[x] * 2
        
        return res
