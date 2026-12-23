class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        diffs = [abs(nums1[i] - nums2[i]) for i in range(len(nums1))]

        res = 0
        for num in diffs:
            res += num * num

        k = k1 + k2
        if res <= k:
            return 0

        count = Counter(diffs)
        maxHeap = [(-val, c) for val, c in count.items()]
        heapq.heapify(maxHeap)

        while k > 0 and maxHeap:
            negTop, cnt = heapq.heappop(maxHeap)
            top = -negTop
            nxt = -maxHeap[0][0] if maxHeap else 0

            reducible = cnt * (top - nxt)
            if k >= reducible:
                k -= reducible
                if maxHeap and -maxHeap[0][0] == nxt:
                    _, nxtCnt = heapq.heappop(maxHeap)
                    heapq.heappush(maxHeap, (-nxt, nxtCnt + cnt))
                elif nxt > 0:
                    heapq.heappush(maxHeap, (-nxt, cnt))
            else:
                q, r = divmod(k, cnt)
                newVal = top - q
                if r > 0:
                    heapq.heappush(maxHeap, (-(newVal - 1), r))
                if cnt - r > 0:
                    heapq.heappush(maxHeap, (-newVal, cnt - r))
                k = 0

        total = 0
        
        for negVal, cnt in maxHeap:
            total += (-negVal) * (-negVal) * cnt
        return total
