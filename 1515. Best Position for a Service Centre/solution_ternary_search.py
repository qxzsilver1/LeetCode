class Solution:
    def getMinDistSum(self, positions: list[list[int]]) -> float:
        def dist_sum(x, y):
            return sum(math.hypot(px - x, py - y) for px, py in positions)

        def best_for_x(x):
            lo, hi = 0.0, 100.0
            for _ in range(100):
                m1 = lo + (hi - lo) / 3
                m2 = hi - (hi - lo) / 3
                if dist_sum(x, m1) < dist_sum(x, m2):
                    hi = m2
                else:
                    lo = m1
            return dist_sum(x, (lo + hi) / 2)

        lo, hi = 0.0, 100.0
        
        for _ in range(100):
            m1 = lo + (hi - lo) / 3
            m2 = hi - (hi - lo) / 3
            if best_for_x(m1) < best_for_x(m2):
                hi = m2
            else:
                lo = m1

        return best_for_x((lo + hi) / 2)
