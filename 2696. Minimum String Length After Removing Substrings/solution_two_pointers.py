class Solution:
    def minLength(self, s: str) -> int:
        chars = list(s)
        w = 0
        
        for r in range(len(chars)):
            chars[w] = chars[r]
            if w > 0 and (
                (chars[w - 1] == "A" and chars[w] == "B") or
                (chars[w - 1] == "C" and chars[w] == "D")
            ):
                w -= 1
            else:
                w += 1
        return w
