class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        upper_bound = 100001
        adj_mat = [[] for _ in range(upper_bound)]
        visited = [False] * upper_bound

        s = [c for c in s]

        for edge in pairs:
            src, dst = edge
            adj_mat[src].append(dst)
            adj_mat[dst].append(src)
        
        for node in range(len(s)):
            if not visited[node]:
                chars_list, idx_list = [], []

                def dfs(node):
                    chars_list.append(s[node])
                    idx_list.append(node)

                    visited[node] = True

                    for nei in adj_mat[node]:
                        if not visited[nei]:
                            dfs(nei)
                
                dfs(node)

                chars_list.sort()
                idx_list.sort()

                for i in range(len(chars_list)):
                    s[idx_list[i]] = chars_list[i]
        
        return ''.join(s)
