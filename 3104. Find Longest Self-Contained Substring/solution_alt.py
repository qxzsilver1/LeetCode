class Solution:
    def maxSubstringLength(self, s: str) -> int:
        n = len(s)
        first, last = {}, {}
        for i, c in enumerate(s):
            first.setdefault(c, i)
            last[c] = i

        best = -1
        for start in first.values():
            end = start
            for j in range(start, n):
                if first[s[j]] < start:
                    break
                end = max(end, last[s[j]])
                if j == end and end - start + 1 < n:
                    best = max(best, end - start + 1)

        return best
