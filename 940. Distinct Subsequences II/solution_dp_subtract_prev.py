class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        last = [0] * 26

        for i in range(1, n + 1):
            idx = ord(s[i - 1]) - ord('a')
            dp[i] = 2 * dp[i - 1] % MOD
            if last[idx] > 0:
                dp[i] = (dp[i] - dp[last[idx] - 1]) % MOD
            last[idx] = i

        return (dp[n] - 1) % MOD
