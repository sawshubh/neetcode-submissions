# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        heads_list = []
        for linked_list in lists:
            ll_head = linked_list
            heads_list.append(ll_head)

        merge_list = []
        for head in heads_list:
            current = head
            while current:
                merge_list.append(current.val)
                current = current.next
        
        dummy = ListNode(0)
        current = dummy

        for val in sorted(merge_list):
            current.next = ListNode(val)
            current = current.next
        
        return dummy.next

            
        