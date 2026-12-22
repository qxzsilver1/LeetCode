class Solution:
    def minJumps(self, arr: List[int]) -> int:
        n = len(arr)
        groups = defaultdict(list)
        
        for i, value in enumerate(arr):
            groups[value].append(i)

        visited = [False] * n
        visited[0] = True
        q = deque([0])
        steps = 0
        
        while q:
            for _ in range(len(q)):
                i = q.popleft()
                if i == n - 1:
                    return steps
                for j in [i - 1, i + 1] + groups.pop(arr[i], []):
                    if 0 <= j < n and not visited[j]:
                        visited[j] = True
                        q.append(j)
            steps += 1
        return -1
