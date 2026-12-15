class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROWS, COLS = len(land), len(land[0])

        res = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c]:
                    x, y = r, c

                    while x < ROWS and land[x][c]:
                        y = c

                        while y < COLS and land[x][y]:
                            land[x][y] = 0
                            y += 1
                        x += 1
                    
                    res.append([r, c, x - 1, y - 1])
        
        return res
