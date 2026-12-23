class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        total = 0
        
        for i in range(n):
            total += strategy[i] * prices[i]

        best = 0
        half = k // 2
        
        for l in range(n - k + 1):
            old = 0
            
            for i in range(l, l + k):
                old += strategy[i] * prices[i]
            new = 0
            
            for i in range(l + half, l + k):
                new += prices[i]
            best = max(best, new - old)

        return total + best
