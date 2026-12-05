class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)

        l, r = 0, n - 1

        while l <= r:
            m = l + (r - l) // 2

            if citations[m] == n - m:
                return n - m
            
            if citations[m] < n - m:
                l = m + 1
            else:
                r = m - 1
        
        return n - l
