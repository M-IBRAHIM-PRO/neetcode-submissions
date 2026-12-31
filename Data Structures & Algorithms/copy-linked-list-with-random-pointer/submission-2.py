"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # oldCopy={None:None}

        # # 1st pass
        # curr=head
        # while curr:
        #     copy=Node(curr.val)
        #     oldCopy[curr]=copy
        #     curr=curr.next    

        # # 2nd pass
        # curr=head
        # while curr:
        #     copy=oldCopy[curr]
        #     copy.next=oldCopy[curr.next]
        #     copy.random=oldCopy[curr.random]
        #     curr=curr.next
        # return oldCopy[head] 

        oldCopy ={None:None}

        # 1st pass : Creates the nodes and store them in the hashMap
        curr=head
        while curr:
            copy=Node(curr.val)
            oldCopy[curr]=copy
            curr=curr.next

        # 2nd pass : Creates the deep copy
        curr=head
        while curr:
            copy=oldCopy[curr]
            copy.next=oldCopy[curr.next]
            copy.random=oldCopy[curr.random]
            curr=curr.next
        return oldCopy[head]           

