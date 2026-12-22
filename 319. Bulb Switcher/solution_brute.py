class Solution:
    def bulbSwitch(self, n: int) -> int:
        res = 0

        for bulb in range(1, n + 1):
            divisors = 0
            d = 1
            while d * d <= bulb:
                if bulb % d == 0:
                    divisors += 1 if d * d == bulb else 2
                d += 1
            if divisors % 2 == 1:
                res += 1

        return res
