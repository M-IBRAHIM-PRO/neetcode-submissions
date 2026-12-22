class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # curr = head
        # prev = None
        
        # while curr is not None:
        #     nxt = curr.next     # Save the next node
        #     curr.next = prev    # Reverse the current node's pointer
        #     prev = curr         # Move prev forward to current node
        #     curr = nxt          # Move curr forward to the saved next node
            
        # return prev

        curr = head
        pre = None

        while curr is not None:
            nxt=curr.next
            curr.next=pre
            pre=curr
            curr=nxt
        return pre    
