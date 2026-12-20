class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minB = prices[0]
        maxP = 0
        l = 0; r = l + 1
        n = len(prices)

        while r < n:
            B = prices[l]
            S = prices[r]
            p = S - minB
            maxP = max(maxP, p)
            minB = min(minB, S)

            if p > 0:
                r += 1
            else:
                l += 1; r += 1
        return int(maxP)