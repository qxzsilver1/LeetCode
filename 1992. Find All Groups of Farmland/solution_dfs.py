class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROWS, COLS = len(land), len(land[0])
        curr_row, curr_col = 0, 0
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        visited = [[False] * COLS for _ in range(ROWS)]
        res = []

        def dfs(r, c):
            nonlocal curr_row, curr_col

            visited[r][c] = True
            
            curr_row = max(curr_row, r)
            curr_col = max(curr_col, c)

            for dx, dy in dirs:
                nr, nc = r + dx, c + dy

                if 0 <= nc < COLS and 0 <= nr < ROWS and not visited[nr][nc] and land[nr][nc] == 1:
                    dfs(nr, nc)
        
        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c] == 1 and not visited[r][c]:
                    curr_row, curr_col = 0, 0

                    dfs(r, c)

                    res.append([r, c, curr_row, curr_col])
        
        return res
