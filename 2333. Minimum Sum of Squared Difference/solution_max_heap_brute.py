class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        diffs = [abs(nums1[i] - nums2[i]) for i in range(len(nums1))]
        maxHeap = [-d for d in diffs]
        heapq.heapify(maxHeap)

        k = k1 + k2
        
        while k > 0 and maxHeap[0] < 0:
            cur = -heapq.heappop(maxHeap)
            cur -= 1
            heapq.heappush(maxHeap, -cur)
            k -= 1

        return sum(d * d for d in maxHeap)
