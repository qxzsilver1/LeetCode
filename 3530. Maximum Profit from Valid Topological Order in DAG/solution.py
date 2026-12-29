class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        predecessors = [0] * n

        for u, v in edges:
            predecessors[v] |= 1 << u
        
        nodes = [(1 << v, predecessors[v], score[v]) for v in range(n)]

        prof_mat = [-1] * (1 << n)
        prof_mat[0] = 0

        for s, profit in enumerate(prof_mat):
            if profit == -1:
                continue
            
            pos = s.bit_count() + 1

            for bit, need, val in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * val

                if candidate > prof_mat[t]:
                    prof_mat[t] = candidate
        
        return prof_mat[-1]
