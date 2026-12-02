class Solution:
    def similarRGB(self, color: str) -> str:
        digits = '0123456789abcdef'
        r, g, b = int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)

        best = float('-inf')
        best_x, best_y, best_z = 0, 0, 0

        for x in range(16):
            for y in range(16):
                for z in range(16):
                    temp = - (r - 17 * x) ** 2 - (g - 17 * y) ** 2 - (b - 17 * z) ** 2

                    if temp > best:
                        best = temp
                        best_x, best_y, best_z = x, y, z
        
        return '#' + digits[best_x] * 2 + digits[best_y] * 2 + digits[best_z] * 2
