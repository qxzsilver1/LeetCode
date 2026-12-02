class Solution:
    def maxTransactions(self, transactions: List[int]) -> int:
        max_neg_heap = []

        balance = 0
        cnt = 0

        for t in transactions:
            balance += t
            cnt += 1

            if t < 0:
                heappush(max_neg_heap, t)
            
            if balance < 0:
                balance -= heappop(max_neg_heap)
                cnt -= 1
        
        return cnt
