class Solution:
    def maxJumps(self, arr: List[int], d: int) -> int:
        n = len(arr)
        memo = [0] * n

        def dfs(i):
            if memo[i]:
                return memo[i]

            res = 1
            for step in (-1, 1):
                j = i + step
                while 0 <= j < n and abs(j - i) <= d and arr[j] < arr[i]:
                    res = max(res, 1 + dfs(j))
                    j += step

            memo[i] = res
            return res

        return max(dfs(i) for i in range(n))
