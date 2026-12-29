class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        parent = [-1] * n
        order = [0]

        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)
        
        size = [1] * n
        res = [0] * n

        for v in reversed(order[1:]):
            p = parent[v]
            size[p] += size[v]
            res[p] += res[v] + size[v]
        
        for v in order[1:]:
            res[v] =res[parent[v]] + n - 2 * size[v]
        
        return res
