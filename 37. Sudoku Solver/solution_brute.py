class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        def isValid(r, c, ch):
            for i in range(9):
                if board[r][i] == ch or board[i][c] == ch:
                    return False
                if board[3 * (r // 3) + i // 3][3 * (c // 3) + i % 3] == ch:
                    return False
            return True

        def dfs(r, c):
            if r == 9:
                return True
            if c == 9:
                return dfs(r + 1, 0)
            if board[r][c] != ".":
                return dfs(r, c + 1)

            for ch in "123456789":
                if isValid(r, c, ch):
                    board[r][c] = ch
                    if dfs(r, c + 1):
                        return True
                    board[r][c] = "."
            return False

        dfs(0, 0)
