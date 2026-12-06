class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        n = len(s)
        
        cnt = defaultdict(int)

        j = 0

        for i in range(n):
            cnt[s[i]] += 1

            if len(cnt) > 2:
                cnt[s[j]] -= 1

                if cnt[s[j]] == 0:
                    cnt.pop(s[j])
                j += 1
        
        return i - j + 1
