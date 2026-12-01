class Solution:
    def findPattern(self, board: List[List[int]], pattern: List[str]) -> List[int]:
        h, w = len(pattern), len(pattern[0])
        for r in range(len(board) - h + 1):
            for c in range(len(board[0]) - w + 1):
                forward, reverse = {}, {}
                valid = True
                for i in range(h):
                    for j in range(w):
                        ch, digit = pattern[i][j], board[r + i][c + j]
                        if (
                            (ch.isdigit() and int(ch) != digit)
                            or (ch in forward and forward[ch] != digit)
                            or (digit in reverse and reverse[digit] != ch)
                        ):
                            valid = False
                            break
                        forward[ch], reverse[digit] = digit, ch
                    if not valid:
                        break
                if valid:
                    return [r, c]
        return [-1, -1]
