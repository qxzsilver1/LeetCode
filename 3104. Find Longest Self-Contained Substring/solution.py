class Solution:
    def maxSubstringLength(self, s: str) -> int:
        occurrences = defaultdict(list)

        for i in range(len(s)):
            if s[i] not in occurrences:
                occurrences[s[i]] = [i, i]
            else:
                occurrences[s[i]][1] = i
        
        max_len = -1

        for c1 in occurrences:
            start, end = occurrences[c1]

            for i in range(start, len(s)):
                c2 = s[i]

                if occurrences[c2][0] < start:
                    break
                
                end = max(end, occurrences[c2][1])

                if end == i and end - start + 1 != len(s):
                    max_len = max(max_len, end - start + 1)
        
        return max_len
