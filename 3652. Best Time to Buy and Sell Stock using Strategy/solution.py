class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        
        profit = [0] * (n + 1)
        price_prefix = [0] * (n + 1)
        
        for i in range(n):
            profit[i + 1] = profit[i] + strategy[i] * prices[i]
            price_prefix[i + 1] = price_prefix[i] + prices[i]

        best = 0
        half = k // 2
        
        for l in range(n - k + 1):
            old = profit[l + k] - profit[l]
            new = price_prefix[l + k] - price_prefix[l + half]
            best = max(best, new - old)

        return profit[n] + best
