class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        t = head

        while t:
            arr.append(t)
            t = t.next

        left, right = 0, len(arr) - 1

        dummy = ListNode()
        curr = dummy

        while left <= right:
            curr.next = arr[left]
            curr = curr.next
            left += 1

            if left <= right:
                curr.next = arr[right]
                curr = curr.next
                right -= 1

        curr.next = None