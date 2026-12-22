class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        
        for i in range(n):
            dp[i][i] = nums[i]

        for l in range(n - 2, -1, -1):
            for r in range(l + 1, n):
                dp[l][r] = max(nums[l] - dp[l + 1][r], nums[r] - dp[l][r - 1])

        return dp[0][n - 1] >= 0
