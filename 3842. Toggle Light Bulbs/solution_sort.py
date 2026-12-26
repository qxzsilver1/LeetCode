class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        cnt = 1

        n = len(bulbs)

        res = []

        bulbs.sort()

        for i in range(n - 1):
            if bulbs[i + 1] == bulbs[i]:
                cnt += 1
            else:
                if cnt & 1:
                    res.append(bulbs[i])
                
                cnt = 1
        
        if cnt & 1:
            res.append(bulbs[n - 1])
        
        return res
