class Solution:
    def maximumSumScore(self, nums: list[int]) -> int:
        total = sum(nums)

        prefix_sum = 0
        res = total

        for val in nums:
            res = max(res, total - prefix_sum)
            prefix_sum += val
            res = max(res, prefix_sum)
        
        return res
