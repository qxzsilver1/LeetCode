class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        cnt = [1] * n
        res = [0] * n

        def dfs(node = 0, parent = None):
            for child in graph[node]:
                if child != parent:
                    dfs(child, node)
                    cnt[node] += cnt[child]
                    res[node] += res[child] + cnt[child]
        
        def dfs2(node = 0, parent = None):
            for child in graph[node]:
                if child != parent:
                    res[child] = res[node] - cnt[child] + n - cnt[child]
                    dfs2(child, node)
        
        dfs()
        dfs2()
        
        return res
