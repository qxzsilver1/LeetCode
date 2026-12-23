class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        diffs = [abs(a - b) for a, b in zip(nums1, nums2)]
        k = k1 + k2

        def cost(cap: int) -> int:
            return sum(d - cap for d in diffs if d > cap)

        lo, hi = 0, max(diffs)
        
        while lo < hi:
            mid = (lo + hi) // 2
            if cost(mid) <= k:
                hi = mid
            else:
                lo = mid + 1

        cap = lo
        extra = k - cost(cap) if cap > 0 else 0

        res = 0
        
        for d in diffs:
            if d < cap:
                res += d * d
            elif extra > 0:
                res += (cap - 1) ** 2
                extra -= 1
            else:
                res += cap * cap
        return res
