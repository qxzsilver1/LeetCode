class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        n = len(s1)
        memo = {}

        def dfs(i, j, k):
            if k == 1:
                return s1[i] == s2[j]
            if (i, j, k) in memo:
                return memo[(i, j, k)]

            res = False
            for l in range(1, k):
                if dfs(i, j, l) and dfs(i + l, j + l, k - l):
                    res = True
                    break
                if dfs(i, j + k - l, l) and dfs(i + l, j, k - l):
                    res = True
                    break

            memo[(i, j, k)] = res
            return res

        return dfs(0, 0, n)
