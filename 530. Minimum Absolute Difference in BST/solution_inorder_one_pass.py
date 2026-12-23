# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        self.min_distance = 1e9

        self.prev_node = None

        def inorder(node):
            if node is None:
                return
            
            inorder(node.left)

            if self.prev_node is not None:
                self.min_distance = min(self.min_distance, node.val - self.prev_node)
            
            self.prev_node = node.val
            inorder(node.right)
        
        inorder(root)

        return self.min_distance
