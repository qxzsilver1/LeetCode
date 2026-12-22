class Solution:
    def calculate(self, s: str) -> int:
        res = 0
        num = 0
        sign = 1
        stack = [1]

        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            elif c == '+' or c == '-':
                res += sign * num
                num = 0
                sign = stack[-1] if c == '+' else -stack[-1]
            elif c == '(':
                stack.append(sign)
            elif c == ')':
                res += sign * num
                num = 0
                stack.pop()

        return res + sign * num
