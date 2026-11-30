class Solution:
    def kthSmallestSubarraySum(self, nums: list[int], k: int) -> int:
        lo, hi = min(nums), sum(nums)

        while lo < hi:
            mid = (lo + hi) // 2
            l = total = cnt = 0

            for r, val in enumerate(nums):
                total += val

                while total > mid:
                    total -= nums[l]
                    l += 1
                cnt += r - l + 1
            
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        
        return lo
