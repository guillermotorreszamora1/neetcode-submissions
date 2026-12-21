# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None:
            return False
        one_step = head.next
        if one_step == None:
            return False
        two_step = head.next.next
        if two_step == None:
            return False
        while True:
            print(f"ONE_STEP:{one_step.val}_{one_step.next}")
            print(f"TWO_STEP:{two_step.val}_{two_step.next}")
            if one_step == two_step:
                return True
            one_step = one_step.next
            if two_step.next == None:
                return False
            two_step = two_step.next.next
            if two_step == None:
                return False