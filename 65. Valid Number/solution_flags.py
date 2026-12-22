class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = seen_dot = seen_exp = False

        for i, c in enumerate(s):
            if '0' <= c <= '9':
                seen_digit = True
            elif c == '+' or c == '-':
                if i > 0 and s[i - 1] != 'e' and s[i - 1] != 'E':
                    return False
            elif c == 'e' or c == 'E':
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                seen_digit = False
            elif c == '.':
                if seen_dot or seen_exp:
                    return False
                seen_dot = True
            else:
                return False

        return seen_digit
