# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        
        def dfs(node, is_left):
            if node.left is None and node.right is None:
                return node.val if is_left else 0
            
            total = 0

            if node.left:
                total += dfs(node.left, True)
            
            if node.right:
                total += dfs(node.right, False)
            
            return total
        
        return dfs(root, False)
