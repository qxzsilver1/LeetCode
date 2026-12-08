class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        res = -1

        min_avg_diff = math.inf

        prefix_sum, suffix_sum = [0] * (n + 1), [0] * (n + 1)

        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]
        
        for i in range(n - 1, -1, -1):
            suffix_sum[i] = suffix_sum[i + 1] + nums[i]
        
        for i in range(n):
            left_avg = prefix_sum[i + 1]
            left_avg //= (i + 1)

            right_avg = suffix_sum[i + 1]

            if i != n - 1:
                right_avg //= (n - i - 1)
            
            curr_diff = abs(left_avg - right_avg)

            if curr_diff < min_avg_diff:
                min_avg_diff = curr_diff
                res = i
        
        return res
        
        return res
