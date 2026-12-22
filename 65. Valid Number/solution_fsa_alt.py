class Solution:
    def isNumber(self, s: str) -> bool:
        trans = [
            [2, 1, 4, -1],
            [2, -1, 4, -1],
            [2, -1, 3, 6],
            [5, -1, -1, 6],
            [5, -1, -1, -1],
            [5, -1, -1, 6],
            [8, 7, -1, -1],
            [8, -1, -1, -1],
            [8, -1, -1, -1],
        ]
        state = 0

        for c in s:
            if '0' <= c <= '9':
                cls = 0
            elif c == '+' or c == '-':
                cls = 1
            elif c == '.':
                cls = 2
            elif c == 'e' or c == 'E':
                cls = 3
            else:
                return False

            state = trans[state][cls]
            if state == -1:
                return False

        return state in (2, 3, 5, 8)
