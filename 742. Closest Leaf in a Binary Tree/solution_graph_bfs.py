# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findClosestLeaf(self, root: TreeNode | None, k: int) -> int:
        graph = defaultdict(list)
        leaves = set()
        stack = [root]

        while stack:
            node = stack.pop()
            if not node.left and not node.right:
                leaves.add(node.val)
            if node.left:
                graph[node.val].append(node.left.val)
                graph[node.left.val].append(node.val)
                stack.append(node.left)
            if node.right:
                graph[node.val].append(node.right.val)
                graph[node.right.val].append(node.val)
                stack.append(node.right)

        queue = deque([k])
        visited = {k}
        
        while queue:
            u = queue.popleft()
            if u in leaves:
                return u
            for w in graph[u]:
                if w not in visited:
                    visited.add(w)
                    queue.append(w)

        return -1
