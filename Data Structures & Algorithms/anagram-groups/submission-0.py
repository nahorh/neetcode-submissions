class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = dict()
        for s in strs:
            tmp = "".join(sorted(s))
            if tmp in hm.keys():
                hm[tmp].append(s)
            else:
                hm[tmp] = [s]
        ans = []
        for k in hm.keys():
            ans.append(hm[k])
        return ans