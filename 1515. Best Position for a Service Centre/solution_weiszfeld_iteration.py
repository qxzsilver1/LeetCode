class Solution:
    def getMinDistSum(self, positions: list[list[int]]) -> float:
        def total(x, y):
            return sum(math.hypot(px - x, py - y) for px, py in positions)

        n = len(positions)
        x = sum(p[0] for p in positions) / n
        y = sum(p[1] for p in positions) / n

        for _ in range(100000):
            coincident = 0
            weight = sum_x = sum_y = pull_x = pull_y = 0.0
            for px, py in positions:
                d = math.hypot(px - x, py - y)
                if d < 1e-12:
                    coincident += 1
                    continue
                weight += 1 / d
                sum_x += px / d
                sum_y += py / d
                pull_x += (px - x) / d
                pull_y += (py - y) / d

            if weight == 0:
                break

            nx, ny = sum_x / weight, sum_y / weight
            if coincident > 0:
                pull = math.hypot(pull_x, pull_y)
                if pull <= coincident:
                    break
                t = coincident / pull
                nx = (1 - t) * nx + t * x
                ny = (1 - t) * ny + t * y

            moved = math.hypot(nx - x, ny - y)
            x, y = nx, ny
            if moved < 1e-10:
                break

        best = total(x, y)
        
        for px, py in positions:
            best = min(best, total(px, py))
        return best
