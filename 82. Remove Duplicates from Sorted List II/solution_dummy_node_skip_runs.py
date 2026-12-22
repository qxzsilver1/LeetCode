# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        
        while prev.next:
            node = prev.next
            if node.next and node.next.val == node.val:
                while node.next and node.next.val == node.val:
                    node = node.next
                prev.next = node.next
            else:
                prev = node
        return dummy.next
