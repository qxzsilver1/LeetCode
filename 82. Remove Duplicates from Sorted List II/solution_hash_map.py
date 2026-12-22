# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        count = {}
        cur = head
        
        while cur:
            count[cur.val] = count.get(cur.val, 0) + 1
            cur = cur.next

        dummy = ListNode(0)
        tail = dummy
        cur = head
        
        while cur:
            if count[cur.val] == 1:
                tail.next = cur
                tail = cur
            cur = cur.next
        tail.next = None
        
        return dummy.next
