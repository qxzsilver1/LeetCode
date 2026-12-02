# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def checkEqualTree(self, root: TreeNode | None) -> bool:
        nodes = [root]
        parents = [-1]

        sums = []

        for i, node in enumerate(nodes):
            sums.append(node.val)

            for child in [node.left, node.right]:
                if child:
                    nodes.append(child)
                    parents.append(i)
        
        for i in range(len(nodes) - 1, 0, -1):
            sums[parents[i]] += sums[i]
        
        return any(2 * v == sums[0] for v in sums[1:])
