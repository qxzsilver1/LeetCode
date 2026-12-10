class Solution:
    def unhappyFriends(self, n: int, preferences: list[list[int]], pairs: list[list[int]]) -> int:
        mapping = {}

        for x, y in pairs:
            mapping[x] = preferences[x][:preferences[x].index(y)]
            mapping[y] = preferences[y][:preferences[y].index(x)]
        
        res = 0

        for u in mapping:
            for v in mapping[u]:
                if u in mapping[v]:
                    res += 1
                    break
        
        return res
