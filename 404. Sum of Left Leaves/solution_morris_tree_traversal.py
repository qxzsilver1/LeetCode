# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        
        res = 0

        curr = root

        while curr:
            if curr.left is None:
                curr = curr.right
            else:
                prev = curr.left
                
                if prev.left is None and prev.right is None:
                    res += prev.val
                
                while prev.right and prev.right is not curr:
                    prev = prev.right
                
                if prev.right is None:
                    prev.right = curr
                    curr = curr.left
                else:
                    prev.right = None
                    curr = curr.right
        
        return res
        
        return dfs(root, False)
