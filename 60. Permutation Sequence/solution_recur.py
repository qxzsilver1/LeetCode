class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        fact = [1] * (n + 1)
        
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i

        def build(digits, k):
            if not digits:
                return ""
            block = fact[len(digits) - 1]
            idx = (k - 1) // block
            d = digits.pop(idx)
            return d + build(digits, k - idx * block)

        return build([str(i) for i in range(1, n + 1)], k)
