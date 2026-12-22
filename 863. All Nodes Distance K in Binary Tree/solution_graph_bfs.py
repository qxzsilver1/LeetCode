# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        graph = defaultdict(list)

        def build(node):
            for child in (node.left, node.right):
                if child:
                    graph[node.val].append(child.val)
                    graph[child.val].append(node.val)
                    build(child)

        build(root)
        layer = [target.val]
        seen = {target.val}
        
        for _ in range(k):
            if not layer:
                break
            following = []
            
            for u in layer:
                for v in graph[u]:
                    if v not in seen:
                        seen.add(v)
                        following.append(v)
            layer = following
        return layer
