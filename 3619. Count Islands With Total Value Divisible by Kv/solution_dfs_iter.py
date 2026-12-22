class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                total = grid[i][j]
                grid[i][j] = 0
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= u < m and 0 <= v < n and grid[u][v]:
                            total += grid[u][v]
                            grid[u][v] = 0
                            stack.append((u, v))
                if total % k == 0:
                    count += 1
        return count
