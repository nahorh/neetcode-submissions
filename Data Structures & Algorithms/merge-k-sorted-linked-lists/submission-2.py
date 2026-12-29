# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        arr = []


        for head in lists:
            if head is None:
                continue
            t = head
            while t:
                arr.append(t.val)
                t = t.next
        # print(arr)

        if not lists :
            return None
        
        if not arr:
            return None

        arr.sort()
        # print(arr)


        head = ListNode(arr[0])
        tmp = head

        for i in range(1, len(arr)):
            tmp1 = ListNode(arr[i])
            tmp.next = tmp1
            tmp = tmp1
        
        return head