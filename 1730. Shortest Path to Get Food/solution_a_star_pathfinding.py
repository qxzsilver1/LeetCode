class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        start = None
        foods = []

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '*':
                    start = [r, c]
                elif grid[r][c] == '#':
                    foods.append([r, c])
        
        if not foods:
            return -1

        seen = set()

        def calculateDistance(r, c):
            return min(abs(food[0] - r) + abs(food[1] - c) for food in foods)

        pq = [(calculateDistance(start[0], start[1]), 0, start[0], start[1])]

        while pq:
            est_cost, steps_taken, r, c = heapq.heappop(pq)
            
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] != 'X') or (nr, nc) in seen:
                    continue
                
                if grid[nr][nc] == '#':
                    return steps_taken + 1
                
                seen.add((nr, nc))
                new_est = calculateDistance(nr, nc)

                heapq.heappush(pq, (new_est + steps_taken + 1, steps_taken + 1, nr, nc))
        
        return -1
