class Solution:
    def equalizeWater(self, buckets: list[int], loss: int) -> float:
        lo, hi = 0.0, float(max(buckets))

        keep = (100 - loss) / 100.0

        for _ in range(60):
            m = (lo + hi) / 2.0

            balance = 0.0

            for v in buckets:
                if v >= m:
                    balance += (v - m) * keep
                else:
                    balance += v - m
            
            if balance >= 0.0:
                lo = m
            else:
                hi = m
        
        return lo
