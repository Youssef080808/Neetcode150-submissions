# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Calculate linked list length
        current = head
        length = 0
        while current is not None:
            length+=1
            current = current.next
        target_i = length-n
        i = 0 
        current = head
        prev = None 
        while current is not None:
            if i == target_i:
                if prev is None:
                    head = current.next
                else:
                    prev.next = current.next
            i+=1
            prev = current
            current = current.next

        return head
        