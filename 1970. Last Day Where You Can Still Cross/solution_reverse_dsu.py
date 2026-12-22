class Solution:
    def latestDayToCross(self, row: int, col: int, cells: list[list[int]]) -> int:
        n = row * col
        top, bottom = n, n + 1
        parent = list(range(n + 2))
        size = [1] * (n + 2)
        land = [False] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for day in range(n - 1, -1, -1):
            r, c = cells[day][0] - 1, cells[day][1] - 1
            cell = r * col + c
            land[cell] = True

            if r == 0:
                union(cell, top)
            if r == row - 1:
                union(cell, bottom)
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < row and 0 <= nc < col and land[nr * col + nc]:
                    union(cell, nr * col + nc)

            if find(top) == find(bottom):
                return day

        return 0
