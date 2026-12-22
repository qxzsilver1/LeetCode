class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        cash, hold = 0, -prices[0]

        for i in range(1, len(prices)):
            price = prices[i]
            cash = max(cash, hold + price - fee)
            hold = max(hold, cash - price)

        return cash
