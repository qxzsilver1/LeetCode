class Solution:
    def numTilings(self, n: int) -> int:
        MOD = 10**9 + 7
        full = [0] * (n + 2)
        part = [0] * (n + 2)
        full[0] = full[1] = 1
        part[1] = 1

        for i in range(2, n + 1):
            full[i] = (full[i - 1] + full[i - 2] + 2 * part[i - 2]) % MOD
            part[i] = (part[i - 1] + full[i - 1]) % MOD

        return full[n]
