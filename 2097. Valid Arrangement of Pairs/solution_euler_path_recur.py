class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj_mat = defaultdict(deque)
        indegree, outdegree = defaultdict(int), defaultdict(int)

        for pair in pairs:
            start, end = pair
            adj_mat[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1
        
        res = []

        def visit(node):
            while adj_mat[node]:
                next_node = adj_mat[node].popleft()
                visit(next_node)
            
            res.append(node)
        
        start_node = -1

        for node in outdegree:
            if outdegree[node] == indegree[node] + 1:
                start_node = node
                break
        
        if start_node == -1:
            start_node = pairs[0][0]
        
        visit(start_node)

        res.reverse()

        res_pairs = [ [res[i - 1], res[i]] for i in range(1, len(res)) ]

        return res_pairs
