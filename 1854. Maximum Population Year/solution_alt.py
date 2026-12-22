class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        delta = [0] * 101
        
        for birth, death in logs:
            delta[birth - 1950] += 1
            delta[death - 1950] -= 1
        alive = peak = first = 0
        
        for i, change in enumerate(delta):
            alive += change
            if alive > peak:
                peak = alive
                first = 1950 + i
        
        return first
