class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        COLS = len(matrix[0])
        heights = [0] * (COLS + 1)
        res = 0

        for row in matrix:
            for c in range(COLS):
                heights[c] = heights[c] + 1 if row[c] == "1" else 0

            stack = []
            for i in range(COLS + 1):
                while stack and heights[stack[-1]] >= heights[i]:
                    height = heights[stack.pop()]
                    width = i if not stack else i - stack[-1] - 1
                    res = max(res, height * width)
                stack.append(i)

        return res
