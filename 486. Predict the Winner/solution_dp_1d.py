class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = nums[:]

        for l in range(n - 2, -1, -1):
            for r in range(l + 1, n):
                dp[r] = max(nums[l] - dp[r], nums[r] - dp[r - 1])

        return dp[n - 1] >= 0
