class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = sorted(set(nums))
        n = len(arr)
        if n == 0:
            return 0
        if n == 1:
            return 1
        print(arr)

        ans = -1

        curr = 0
        for i in range(1, n):
            diff = arr[i] - arr[i -1]
            if diff == 1:
                curr += 1
            else:
                curr = 0
            ans = max(ans, curr)
        print(ans)
        return ans + 1
            