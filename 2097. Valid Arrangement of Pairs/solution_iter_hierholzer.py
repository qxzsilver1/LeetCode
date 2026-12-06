class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj_mat = defaultdict(list)
        indegree, outdegree = defaultdict(int), defaultdict(int)

        for pair in pairs:
            start, end = pair
            adj_mat[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1
        
        res = []
        
        start_node = -1

        for node in outdegree:
            if outdegree[node] == indegree[node] + 1:
                start_node = node
                break
        
        if start_node == -1:
            start_node = pairs[0][0]
        
        stack = [start_node]

        while stack:
            node = stack[-1]

            if adj_mat[node]:
                next_node = adj_mat[node].pop(0)
                stack.append(next_node)
            else:
                res.append(node)
                stack.pop()
        
        res.reverse()

        res_pairs = []

        for i in range(1, len(res)):
            res_pairs.append([res[i - 1], res[i]])

        return res_pairs
