class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res = []
        stack = []
        start = 0

        for i, c in enumerate(s):
            if c == "(":
                if not stack:
                    start = i
                stack.append(c)
            else:
                stack.pop()
                if not stack:
                    res.append(s[start + 1:i])

        return "".join(res)
