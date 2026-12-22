class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        res = []
        
        for q in queries:
            busy = set()
            for server, time in logs:
                if q - x <= time <= q:
                    busy.add(server)
            res.append(n - len(busy))
        return res
