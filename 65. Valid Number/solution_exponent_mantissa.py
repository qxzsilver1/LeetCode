class Solution:
    def isNumber(self, s: str) -> bool:
        idx = -1
        for i, c in enumerate(s):
            if c == 'e' or c == 'E':
                idx = i
                break

        if idx == -1:
            return self.valid(s, True)
        return self.valid(s[:idx], True) and self.valid(s[idx + 1:], False)

    def valid(self, part: str, allow_dot: bool) -> bool:
        i = 0
        if i < len(part) and (part[i] == '+' or part[i] == '-'):
            i += 1

        digits = 0
        dots = 0
        while i < len(part):
            c = part[i]
            if '0' <= c <= '9':
                digits += 1
            elif c == '.' and allow_dot and dots == 0:
                dots += 1
            else:
                return False
            i += 1

        return digits > 0
