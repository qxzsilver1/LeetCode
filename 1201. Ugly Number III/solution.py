class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        lcm_abc = math.lcm(lcm_ab, c)

        def countUglyNumbers(x: int) -> int:
            return x // a + x// b + x // c - x // lcm_ab - x // lcm_ac - x // lcm_bc + x // lcm_abc
        
        lo, hi = 1, 2 * 10 ** 9

        while lo < hi:
            m = (lo + hi) // 2

            if countUglyNumbers(m) >= n:
                hi = m
            else:
                lo = m + 1
        
        return lo
