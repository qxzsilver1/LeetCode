"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        if root is None:
            return 0
        
        if len(root.children) == 0:
            return 1

        heights = []

        for child in root.children:
            heights.append(self.maxDepth(child))

        return max(heights) + 1 
