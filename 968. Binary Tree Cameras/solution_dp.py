# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        INF = 10**6

        def dfs(node):
            if not node:
                return INF, 0, 0

            lw, lc, lu = dfs(node.left)
            rw, rc, ru = dfs(node.right)

            withCam = 1 + min(lw, lc, lu) + min(rw, rc, ru)
            covered = min(lw + min(rw, rc), lc + rw)
            uncovered = lc + rc
            return withCam, covered, uncovered

        withCam, covered, _ = dfs(root)
        
        return min(withCam, covered)
