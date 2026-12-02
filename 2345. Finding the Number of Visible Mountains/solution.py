class Solution:
    def visibleMountains(self, peaks: list[list[int]]) -> int:
        intervals = sorted((x - y, x + y) for x, y in peaks)
        intervals.sort(key= lambda p: (p[0], -p[1]))

        res = 0
        farthest = -1
        i = 0

        while i < len(intervals):
            j = i + 1

            while j < len(intervals) and intervals[j] == intervals[i]:
                j += 1
            
            right = intervals[i][1]

            if right > farthest and j == i + 1:
                res += 1
            
            farthest = max(farthest, right)
            i = j
        
        return res
