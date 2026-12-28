class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()  # Anchor node
        curr = dummy         # Pointer to build the new list
        carry = 0            # Stores carry-over digit
        
        # Keep going as long as there is a node in l1, l2, or a leftover carry
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            
            # Calculate sum and new carry
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10
            
            # Link the new node and move the pointer forward
            curr.next = ListNode(digit)
            curr = curr.next
            
            # Advance l1 and l2 if they exist
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            
        return dummy.next
