class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = dict()
        for i in nums:
            hm[i] = hm.get(i, 0) + 1
        hm = sorted(hm.items(),key = lambda item:item[1], reverse = True)
        ans = []
        for i in range(k):
            ans.append(hm[i][0])
        return ans
