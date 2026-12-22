class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        max_heap = []

        for i in range(min(len(nums1), k)):
            for j in range(min(len(nums2), k)):
                total = nums1[i] + nums2[j]
                if len(max_heap) < k:
                    heapq.heappush(max_heap, (-total, nums1[i], nums2[j]))
                elif total < -max_heap[0][0]:
                    heapq.heapreplace(max_heap, (-total, nums1[i], nums2[j]))
                else:
                    break

        return [[u, v] for _, u, v in max_heap]
