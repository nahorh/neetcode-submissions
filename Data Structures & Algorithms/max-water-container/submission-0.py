class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA = -1
        n = len(heights)

        l = 0
        r = n - 1

        while l < r:
            w = r - l
            h = min(heights[l], heights[r])
            maxA = max(maxA, w * h)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return maxA