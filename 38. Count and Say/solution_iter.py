class Solution:
    def countAndSay(self, n: int) -> str:
        res = "1"

        for _ in range(n - 1):
            parts = []
            i = 0

            while i < len(res):
                j = i
                while j < len(res) and res[j] == res[i]:
                    j += 1
                parts.append(str(j - i) + res[i])
                i = j

            res = "".join(parts)

        return res
