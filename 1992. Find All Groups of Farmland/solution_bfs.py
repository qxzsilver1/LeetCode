class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROWS, COLS = len(land), len(land[0])
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        visited = [[False] * COLS for _ in range(ROWS)]
        res = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c] == 1 and not visited[r][c]:
                    q = deque([(r, c)])
                    visited[r][c] = True

                    curr = (0, 0)

                    while q:
                        curr = q.popleft()
                        x, y = curr

                        for dx, dy in dirs:
                            nr, nc = x + dx, y + dy

                            if 0 <= nr < ROWS and 0 <= nc < COLS and not visited[nr][nc] and land[nr][nc] == 1:
                                visited[nr][nc] = True
                                q.append((nr, nc))

                    res.append([r, c, curr[0], curr[1]])
        
        return res
