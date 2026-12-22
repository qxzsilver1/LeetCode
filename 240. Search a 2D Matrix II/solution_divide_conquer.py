class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False
        
        def searchRecur(left, up, right, down):
            if left > right or up > down:
                return False
            elif target < matrix[up][left] or target > matrix[down][right]:
                return False
            
            m = left + (right - left) // 2

            row = up

            while row <= down and matrix[row][m] <= target:
                if matrix[row][m] == target:
                    return True
                row += 1
            
            return searchRecur(left, row, m - 1, down) or searchRecur(m + 1, up, right, row - 1)
        
        return searchRecur(0, 0, len(matrix[0]) - 1, len(matrix) - 1)
