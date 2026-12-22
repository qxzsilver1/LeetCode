class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        events.sort(key=lambda e: e[1])
        used = [False] * 100002
        res = 0

        for start, end in events:
            for d in range(start, end + 1):
                if not used[d]:
                    used[d] = True
                    res += 1
                    break

        return res
