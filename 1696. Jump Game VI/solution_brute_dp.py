class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]

        for i in range(1, n):
            best = dp[i - 1]
            for j in range(max(0, i - k), i):
                best = max(best, dp[j])
            dp[i] = nums[i] + best

        return dp[n - 1]
