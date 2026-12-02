class Solution:
    def similarRGB(self, color: str) -> str:
        def findTarget(color_section):
            num = int(color_section, 16)
            x = round(num / 17)
            return hex(x)[-1] * 2
        
        res = '#'

        for i in range(1, 6, 2):
            res += findTarget(color[i:i + 2])
        
        return res
