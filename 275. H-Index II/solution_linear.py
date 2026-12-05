class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)

        for i, c in enumerate(citations):
            if c >= n - i:
                return n - i
        
        return 0
