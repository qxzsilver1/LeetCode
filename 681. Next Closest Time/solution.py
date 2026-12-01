class Solution:
    def nextClosestTime(self, time: str) -> str:
        start = int(time[:2]) * 60 + int(time[3:])

        for wait in range(1, 1441):
            minutes = (start + wait) % 1440
            candidate = f'{minutes // 60:02d}:{minutes % 60:02d}'

            if all(c in time for c in candidate):
                return candidate
        
        return time
