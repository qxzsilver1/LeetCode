# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def checkEqualTree(self, root: TreeNode | None) -> bool:
        seen = []

        def sum_path(node):
            if not node:
                return 0
            
            seen.append(sum_path(node.left) + sum_path(node.right) + node.val)
            return seen[-1]
        
        total = sum_path(root)
        seen.pop()

        return total / 2.0 in seen
