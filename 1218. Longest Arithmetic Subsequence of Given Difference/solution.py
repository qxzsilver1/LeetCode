class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        dp = {}

        res = 1

        for num in arr:
            curr = dp.get(num - difference, 0)
            dp[num] = curr + 1
            res = max(res, dp[num])
        
        return res
