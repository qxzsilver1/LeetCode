# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: list[list[int]]) -> TreeNode | None:
        left_child = {}
        right_child = {}
        children = set()

        for parent, child, is_left in descriptions:
            if is_left:
                left_child[parent] = child
            else:
                right_child[parent] = child
            children.add(child)

        root_val = 0
        for parent, _, _ in descriptions:
            if parent not in children:
                root_val = parent
                break

        root = TreeNode(root_val)
        queue = deque([root])
        
        while queue:
            node = queue.popleft()
            if node.val in left_child:
                node.left = TreeNode(left_child[node.val])
                queue.append(node.left)
            if node.val in right_child:
                node.right = TreeNode(right_child[node.val])
                queue.append(node.right)
        return root
