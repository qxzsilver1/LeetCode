class Solution:
    def maxSubstringLength(self, s: str) -> int:
        n = len(s)
        first = [-1] * 26
        last = [-1] * 26

        for i, ch in enumerate(s):
            c = ord(ch) - ord('a')
            if first[c] == -1:
                first[c] = i
            last[c] = i

        best = -1
        for l in range(n):
            min_first = n
            max_last = -1
            for r in range(l, n):
                c = ord(s[r]) - ord('a')
                min_first = min(min_first, first[c])
                max_last = max(max_last, last[c])
                if min_first >= l and max_last == r and r - l + 1 < n:
                    best = max(best, r - l + 1)

        return best
