# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # # Using 2-pointer approch
        # dummy=ListNode(0,head) # [1,2,3,4] -> [0,1,2,3,4]
        # left=dummy # [0]
        # right=head # [1]
        # while n > 0 and right:
        #     right=right.next
        #     n-=1
        # # right = 3 its n=2
        # while right:
        #     left=left.next
        #     right=right.next
        # # left = 2, right = Null after 4
        # left.next=left.next.next # [0,1,2,4] 
        # return dummy.next # [1,2,4]

        dummy=ListNode(0,head)
        left=dummy
        right=head
        while n>0 and right:
            right=right.next
            n-=1
        while right:
            left=left.next
            right=right.next
        left.next=left.next.next
        return dummy.next        
        