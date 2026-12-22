class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        free = [[0] * (k + 1) for _ in range(n + 1)]
        hold = [[0] * (k + 1) for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for t in range(1, k + 1):
                free[i][t] = max(free[i + 1][t], hold[i + 1][t] - prices[i])
                hold[i][t] = max(hold[i + 1][t], free[i + 1][t - 1] + prices[i])

        return free[0][k]
