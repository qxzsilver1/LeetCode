class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        n = len(s)
        res = 0
        
        for i in range(n):
            seen = set()
            cnt = curr_len = 0

            for j in range(i, n):
                seen.add(s[j])

                if len(seen) > 2:
                    break
                curr_len += 1
            
            res = max(res, curr_len)
        
        return res
