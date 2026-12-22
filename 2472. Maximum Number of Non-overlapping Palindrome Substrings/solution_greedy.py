class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        n = len(s)

        def isPalindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        res = 0
        start = 0
        
        for i in range(k - 1, n):
            if i - k + 1 >= start and isPalindrome(i - k + 1, i):
                res += 1
                start = i + 1
            elif i - k >= start and isPalindrome(i - k, i):
                res += 1
                start = i + 1

        return res
