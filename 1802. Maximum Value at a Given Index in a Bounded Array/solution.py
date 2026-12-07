class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        def getSum(index, value, n):
            cnt = 0

            if value > index:
                cnt += (value + (value - index)) * (index + 1) // 2
            else:
                cnt += (value + 1) * value // 2 + index - value + 1
            
            if value >= n - index:
                cnt += (value + (value - n + 1 + index)) * (n - index) // 2
            else:
                cnt += (value + 1) * value // 2 + n - index - value
            
            return cnt - value
        
        l, r = 1, maxSum

        while l < r:
            m = (l + r + 1) // 2

            if getSum(index, m, n) <= maxSum:
                l = m
            else:
                r = m - 1
            
        return l
        
