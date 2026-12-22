# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        result, path = [], []

        def visit(node, remaining):
            if not node:
                return
            
            path.append(node.val)
            remaining -= node.val
            
            if not node.left and not node.right and remaining == 0:
                result.append(path.copy())
            visit(node.left, remaining)
            visit(node.right, remaining)
            path.pop()

        visit(root, targetSum)
        
        return result
