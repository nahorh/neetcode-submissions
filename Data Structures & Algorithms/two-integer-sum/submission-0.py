class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        hm = dict()

        for i in range(n):
            s = target - nums[i]
            if s in hm.keys():
                return [hm[s],i]
            hm[nums[i]] = i