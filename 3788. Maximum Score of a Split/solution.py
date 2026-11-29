class Solution:
    def maximumScore(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 2:
            return nums[0] - nums[1]

        prefix_sum = [0] * (n + 1)
        suffix_min = [float(inf)] * (n + 1)

        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]
        
        for i in range(n - 1, 0, -1):
            suffix_min[i - 1] = min(suffix_min[i], nums[i])
        
        res = - 10 ** 9

        for i in range(n):
            res = max(prefix_sum[i + 1] - suffix_min[i], res)
        
        return res
