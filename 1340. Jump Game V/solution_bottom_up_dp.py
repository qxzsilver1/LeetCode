class Solution:
    def maxJumps(self, arr: List[int], d: int) -> int:
        n = len(arr)
        dp = [1] * n

        for i in sorted(range(n), key=lambda i: arr[i]):
            for step in (-1, 1):
                j = i + step
                while 0 <= j < n and abs(j - i) <= d and arr[j] < arr[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
                    j += step

        return max(dp)
