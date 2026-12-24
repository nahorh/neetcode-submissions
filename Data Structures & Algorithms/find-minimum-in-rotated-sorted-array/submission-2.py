class Solution:
    def findMin(self, nums: List[int]) -> int:
        # the worst case complexity is O(n) here
        # i = 1
        # n = len(nums)
        # a = nums

        # while i < n and a[i] >= a[i - 1]:
        #     i += 1
        # if i == n:
        #     return a[0]
        # return a[i]

        # below is binary search approach
        n = len(nums); l = 0; h = n - 1;
        a = nums
        if n == 1:
            return a[0]

        ans = float('INF')

        while l < h:
            m = (l + h) // 2
            ans = min(ans, a[l],a[h],a[m])
            if a[l] > a[m]:
                h = m - 1
            else:
                l = m + 1
        
        return ans