class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        res = -1

        min_avg_diff = math.inf

        curr_prefix_sum = 0
        total_sum = 0

        for i in range(n):
            total_sum += nums[i]
        
        for i in range(n):
            curr_prefix_sum += nums[i]

            left_avg = curr_prefix_sum
            left_avg //= (i + 1)

            right_avg = total_sum - curr_prefix_sum

            if i != n - 1:
                right_avg //= (n - i - 1)
            
            curr_diff = abs(left_avg - right_avg)

            if curr_diff < min_avg_diff:
                min_avg_diff = curr_diff
                res = i
        
        return res
