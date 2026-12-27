# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        remaining = head.next
        current = head
        processed = None
        while remaining:
            current.next = processed
            processed = current
            current = remaining
            remaining = current.next

        current.next = processed
            
        return current