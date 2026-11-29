class Solution:
    def maximumScore(self, nums: List[int]) -> int:
        n = len(nums)

        res = nums[0] - nums[1]
        prefix_sum = 0
        curr_min = nums[n - 1]

        for i in range(n - 1):
            prefix_sum += nums[i]
        
        for i in range(n - 2, -1, -1):
            res = max(res, prefix_sum - curr_min)
            curr_min = min(curr_min, nums[i])
            prefix_sum -= nums[i]
        
        return res
