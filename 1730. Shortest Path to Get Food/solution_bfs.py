class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        start = next((r, c) for r in range(ROWS) for c in range(COLS) if grid[r][c] == '*')

        q = deque([(start[0], start[1], 0)])

        seen = {start}

        while q:
            r, c, dist = q.popleft()

            if grid[r][c] == '#':
                return dist
            
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] != 'X' and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, dist + 1))
        
        return -1
