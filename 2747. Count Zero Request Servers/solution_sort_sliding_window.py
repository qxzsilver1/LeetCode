class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])
        res = [0] * len(queries)
        requests = [0] * (n + 1)
        active = l = r = 0

        for i in sorted(range(len(queries)), key=lambda i: queries[i]):
            q = queries[i]
            while r < len(logs) and logs[r][1] <= q:
                requests[logs[r][0]] += 1
                if requests[logs[r][0]] == 1:
                    active += 1
                r += 1
            while l < r and logs[l][1] < q - x:
                requests[logs[l][0]] -= 1
                if requests[logs[l][0]] == 0:
                    active -= 1
                l += 1
            res[i] = n - active

        return res
