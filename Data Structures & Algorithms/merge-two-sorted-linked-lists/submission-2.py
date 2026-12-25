# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        merged=dummy

        while list1 and list2:
            if list1.val < list2.val:
                merged.next=list1
                list1=list1.next
            elif list2.val <= list1.val:
                merged.next=list2
                list2=list2.next
            merged=merged.next
        if list1:
            merged.next=list1
        elif list2:
            merged.next=list2
        return dummy.next   # returned dummy instead of merged because its at the end ofthe list and dummy points to the head of the merged which is empty node so, we are returning the dummy.next the very first node of the merged list