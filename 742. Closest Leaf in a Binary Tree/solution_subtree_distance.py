# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findClosestLeaf(self, root: TreeNode | None, k: int) -> int:
        nodes = [root]
        vals = []
        parent_idx = [-1]
        left_idx = []
        right_idx = []
        target_idx = 0

        i = 0
        
        while i < len(nodes):
            node = nodes[i]
            vals.append(node.val)
            if node.val == k:
                target_idx = i
            if node.left:
                left_idx.append(len(nodes))
                nodes.append(node.left)
                parent_idx.append(i)
            else:
                left_idx.append(-1)
            if node.right:
                right_idx.append(len(nodes))
                nodes.append(node.right)
                parent_idx.append(i)
            else:
                right_idx.append(-1)
            i += 1

        n = len(nodes)
        down_dist = [0] * n
        down_leaf = [0] * n

        for idx in range(n - 1, -1, -1):
            l, r = left_idx[idx], right_idx[idx]
            if l == -1 and r == -1:
                down_dist[idx] = 0
                down_leaf[idx] = vals[idx]
            elif r == -1 or (l != -1 and down_dist[l] <= down_dist[r]):
                down_dist[idx] = 1 + down_dist[l]
                down_leaf[idx] = down_leaf[l]
            else:
                down_dist[idx] = 1 + down_dist[r]
                down_leaf[idx] = down_leaf[r]

        best_dist = n + 1
        best_leaf = k
        curr = target_idx
        steps = 0
        
        while curr != -1:
            if steps + down_dist[curr] < best_dist:
                best_dist = steps + down_dist[curr]
                best_leaf = down_leaf[curr]
            curr = parent_idx[curr]
            steps += 1

        return best_leaf
