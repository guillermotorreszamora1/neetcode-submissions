# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        current_node = ListNode()
        first_node = ListNode()
        if not list1:
            return list2
        if not list2:
            return list1

        if list1.val < list2.val:
            first_node = list1
            list1 = list1.next
        else:
            first_node = list2
            list2 = list2.next
        
        current_node = first_node
        while list1 and list2:
            if list1.val < list2.val:
                current_node.next = list1
                current_node = list1
                list1 = list1.next
            else:
                current_node.next = list2
                current_node = list2
                list2 = list2.next
        
        if list1:
            current_node.next = list1
        else:
            current_node.next = list2
        
        return first_node