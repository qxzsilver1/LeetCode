# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        length = 0
        node = head
        
        while node:
            length += 1
            node = node.next
        current = head

        def build(lo: int, hi: int) -> Optional[TreeNode]:
            nonlocal current
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            left = build(lo, mid - 1)
            root = TreeNode(current.val, left)
            current = current.next
            root.right = build(mid + 1, hi)
            
            return root

        return build(0, length - 1)
