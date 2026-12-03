# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        itr = head
        rev_list = []
        while itr:
            rev_list.append(itr.val)
            itr = itr.next

        itr = head
        while itr:
            itr.val = rev_list.pop()
            itr = itr.next
        
        return head