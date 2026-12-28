class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr=dummy
        carry =0 
        while l1 or l2 or carry:
            l1_val=l1.val if l1 else 0
            l2_val=l2.val if l2 else 0

            total=l1_val+l2_val+carry
            digit=total%10
            carry=total//10

            nextNode=ListNode(digit)
            curr.next=nextNode
            curr=curr.next

            if l1 is not None:
                l1=l1.next
            if l2 is not None:
                l2=l2.next
        return dummy.next    
