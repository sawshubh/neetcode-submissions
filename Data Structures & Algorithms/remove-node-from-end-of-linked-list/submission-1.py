# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []

        current = head
        while current:
            nodes.append(current)
            current = current.next

        index = 0
        count = 0
        while True:
            if count == len(nodes) - n:
                del nodes[index]
                break
            
            index += 1
            count += 1
        
            if count == len(nodes):
                index = 0
        
        if not nodes:
            return None
        
        head = ListNode(nodes[0].val)
        current = head
        for node in nodes[1:]:
            current.next = ListNode(node.val)
            current = current.next

        return head


        