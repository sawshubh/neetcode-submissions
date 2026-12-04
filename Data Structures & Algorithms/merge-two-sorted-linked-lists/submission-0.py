# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        merge_list = []
        while list1:
            merge_list.append(list1.val)
            list1 = list1.next

        while list2:
            merge_list.append(list2.val)
            list2 = list2.next
        
        sorted_list = sorted(merge_list)
        
        dummy = ListNode(0)
        current = dummy

        for val in sorted_list:
            current.next = ListNode(val)
            current = current.next
        
        return dummy.next


