# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLonelyNodes(self, root: TreeNode | None) -> list[int]:
        res = []

        stack = [root]

        while stack:
            node = stack.pop()

            if node.left and not node.right:
                res.append(node.left.val)
            
            if node.right and not node.left:
                res.append(node.right.val)
            
            if node.left:
                stack.append(node.left)
            
            if node.right:
                stack.append(node.right)
        
        return res

        return res
