class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        papers = [0] * (n + 1)

        for c in citations:
            papers[min(n, c)] += 1
        
        k = n
        s = papers[n]

        while k > s:
            k -= 1
            s += papers[k]
        
        return k
