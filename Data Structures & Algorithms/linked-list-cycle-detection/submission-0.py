# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        current = head
        val_lookup = {}

        while current:
            if current.val in val_lookup:
                return True
            val_lookup[current.val] = current.next
            current = current.next
        
        return False
            
