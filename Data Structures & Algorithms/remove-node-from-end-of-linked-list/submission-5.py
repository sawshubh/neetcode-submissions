# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        current = head

        for _ in range(n):
            if current is None:
                return None
            
            current = current.next
        
        first = current
        dummy = ListNode(0)
        second = dummy
        current = head

        if not first:
            return None

        while current:

            first = first.next
            second = current.next

            if first.next is None:
                second.next = second.next.next
                break

            current = current.next
        
        return head



        