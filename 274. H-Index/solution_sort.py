class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations = sorted(citations)
        n = len(citations)

        i = 0

        while i < n and citations[n - 1 - i] > i:
            i += 1
        
        return i
