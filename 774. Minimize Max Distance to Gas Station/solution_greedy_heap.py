class Solution:
    def minmaxGasDist(self, stations: list[int], k: int) -> float:
        n = len(stations)

        dist_upper = (stations[-1] - stations[0]) / (k + 1)

        heap = [] # (-distance, interval_length, current_station_count)

        for i in range(n - 1):
            interval = stations[i + 1] - stations[i]
            k_i = floor(interval / dist_upper)
            actual_dist = interval / (k_i + 1)

            k -= k_i

            heappush(heap, (-actual_dist, interval, k_i))
        
        for _ in range(k):
            neg_dist, interval, k_i = heappop(heap)
            k_i += 1
            new_dist = interval / (k_i + 1)
            heappush(heap, (-new_dist, interval, k_i))
        
        return -heap[0][0]
