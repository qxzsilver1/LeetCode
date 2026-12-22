class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        left = [0] * n
        min_price = prices[0]

        for i in range(1, n):
            min_price = min(min_price, prices[i])
            left[i] = max(left[i - 1], prices[i] - min_price)

        res = left[n - 1]
        max_price = prices[n - 1]
        right = 0

        for i in range(n - 2, -1, -1):
            max_price = max(max_price, prices[i])
            right = max(right, max_price - prices[i])
            res = max(res, left[i] + right)

        return res
