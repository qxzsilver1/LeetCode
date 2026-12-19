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
        
        stack = [root]

        res = 0

        while stack:
            curr = stack.pop()

            if curr.left and curr.left.left is None and curr.left.right is None:
                res += curr.left.val
            
            if curr.right:
                stack.append(curr.right)
            
            if curr.left:
                stack.append(curr.left)
        
        return res
