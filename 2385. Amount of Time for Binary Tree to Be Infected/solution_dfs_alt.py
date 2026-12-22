# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        sys.setrecursionlimit(200000)
        res = 0

        def dfs(node):
            nonlocal res
            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            if node.val == start:
                res = max(left, right)
                return -1

            if left >= 0 and right >= 0:
                return max(left, right) + 1

            res = max(res, abs(left) + abs(right))
            return min(left, right) - 1

        dfs(root)
        return res
