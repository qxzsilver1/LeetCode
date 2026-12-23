class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        K = k1 + k2
        n = len(nums1)
        maxheap = [-abs(nums1[i] - nums2[i]) for i in range(n)]
        
        if K > -sum(maxheap):
            return 0

        heapq.heapify(maxheap)

        while K > 0:
            curr = -heapq.heappop(maxheap)
            diff = max(K // n, 1)
            heapq.heappush(maxheap, -(curr - diff))
            K -= diff

        return sum(diff * diff for diff in maxheap)
