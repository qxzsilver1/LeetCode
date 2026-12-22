class Solution:
    def latestDayToCross(self, row: int, col: int, cells: list[list[int]]) -> int:
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def can_cross(day):
            blocked = [[False] * col for _ in range(row)]
            
            for r, c in cells[:day]:
                blocked[r - 1][c - 1] = True

            q = deque()
            
            for c in range(col):
                if not blocked[0][c]:
                    blocked[0][c] = True
                    q.append((0, c))

            while q:
                r, c = q.popleft()
                if r == row - 1:
                    return True
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < row and 0 <= nc < col and not blocked[nr][nc]:
                        blocked[nr][nc] = True
                        q.append((nr, nc))
            return False

        l, r = 0, row * col
        
        while l < r:
            m = (l + r + 1) // 2
            if can_cross(m):
                l = m
            else:
                r = m - 1
        return l
