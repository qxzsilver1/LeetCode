class Solution:
    def minJumps(self, arr: List[int]) -> int:
        n = len(arr)
        groups = defaultdict(list)
        
        for i, value in enumerate(arr):
            groups[value].append(i)

        visited = [False] * n
        visited[0] = True
        frontier = [0]
        steps = 0

        while frontier:
            nxt = []
            for i in frontier:
                if i == n - 1:
                    return steps
                for j in [i - 1, i + 1] + groups[arr[i]]:
                    if 0 <= j < n and not visited[j]:
                        visited[j] = True
                        nxt.append(j)
            frontier = nxt
            steps += 1

        return -1
