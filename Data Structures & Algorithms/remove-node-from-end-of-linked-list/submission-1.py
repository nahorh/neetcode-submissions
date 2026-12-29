# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None

        size = 0

        t = head

        while t:
            size += 1
            t = t.next

        if size == n:
            return head.next

        idx = size - n

        tmp = 0; t = head

        while tmp < idx - 1:
            t = t.next
            tmp += 1
        
        print(tmp, t.val)
        
        t.next = t.next.next

        return head
