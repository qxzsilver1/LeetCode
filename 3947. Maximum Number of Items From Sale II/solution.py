class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key= lambda x: x[1])

        max_val = max(factor for factor, _ in items)

        freq = [0] * (max_val + 1)

        for factor, _ in items:
            freq[factor] += 1
        
        for i in range(1, max_val + 1):
            if freq[i] > 0:
                for j in range(2 * i, max_val + 1, i):
                    freq[i] += freq[j]
        
        min_val = items[0][1]

        res = 0

        for factor, price in items:
            if price > min_val * 2:
                break
            
            cnt = freq[factor] - 1
            taken = min(cnt, budget // price)
            
            res += 2 * taken
            budget -= price * taken
        
        res += budget // min_val

        return res
