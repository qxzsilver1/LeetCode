class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        res = 0

        for l in range(n):
            min_val, max_val = math.inf, -math.inf

            for r in range(l, n):
                max_val = max(max_val, nums[r])
                min_val = min(min_val, nums[r])
                res += max_val - min_val
        
        return res
