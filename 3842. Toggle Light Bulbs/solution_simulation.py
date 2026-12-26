class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_on = [False] * 101
        res = []

        for bulb in bulbs:
            bulbs_on[bulb] = not bulbs_on[bulb]
        
        for i in range(1, 101):
            if bulbs_on[i]:
                res.append(i)
        
        return res
