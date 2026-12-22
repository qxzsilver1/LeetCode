# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        def search(target):
            cur = root
            while cur:
                if cur.val == target:
                    return cur
                cur = cur.left if target < cur.val else cur.right
            return None

        def dfs(node):
            if not node:
                return False
            other = search(k - node.val)
            if other and other is not node:
                return True
            return dfs(node.left) or dfs(node.right)

        return dfs(root)
