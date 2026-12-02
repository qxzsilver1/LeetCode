class Solution:
    def minmaxGasDist(self, stations: list[int], k: int) -> float:
        def isPossible(distance):
            return sum(int((stations[i + 1] - stations[i]) /distance) for i in range(len(stations) - 1)) <= k
        
        lo, hi = 0, 10 ** 8

        while hi - lo > 1e-6:
            m = (lo + hi) / 2.0

            if isPossible(m):
                hi = m
            else:
                lo = m
        
        return lo
