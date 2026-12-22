# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoMaxTree(self, root: TreeNode | None, val: int) -> TreeNode | None:
        node = TreeNode(val)
        
        if root is None or root.val < val:
            node.left = root
            return node

        current = root
        
        while current.right is not None and current.right.val > val:
            current = current.right

        node.left = current.right
        current.right = node
        
        return root
