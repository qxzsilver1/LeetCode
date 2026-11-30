class Solution:
    def meetRequirement(self, n: int, lights: list[list[int]], requirement: list[int]) -> int:
        light_delta = [0] * (n + 1)

        for pos, radius in lights:
            light_delta[max(0, pos - radius)] += 1
            light_delta[min(n - 1, pos + radius) + 1] -= 1
        
        brightness = res = 0

        for i in range(n):
            brightness += light_delta[i]
            res += brightness >= requirement[i]
        
        return res
