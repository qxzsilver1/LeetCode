class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        res = -1

        min_avg_diff = math.inf

        for i in range(n):
            left_avg = 0

            for i in range(i + 1):
                left_avg += nums[i]
            left_avg //= (i + 1)

            right_avg = 0

            for j in range(i + 1, n):
                right_avg += nums[j]
            
            if i != n - 1:
                right_avg //= (n - i - 1)
            
            curr_diff = abs(left_avg - right_avg)

            if curr_diff < min_avg_diff:
                min_avg_diff = curr_diff
                res = i
        
        return res
