"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        stack = []

        if root is not None:
            stack.append((root, 1))
        
        depth = 0

        while stack:
            curr = stack.pop()
            root, curr_depth = curr

            if root is not None:
                depth = max(depth, curr_depth)

                for c in root.children:
                    stack.append((c, curr_depth + 1))
        
        return depth
