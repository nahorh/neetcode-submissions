class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hm = set()
        l = 0; r = 0;
        # currL = 0
        maxL = 0
        n = len(s)
        while r < n and l <= r:
            if s[r] in hm:
                while s[r] in hm:
                    hm.remove(s[l])
                    l += 1
                    # currL -= 1
                hm.add(s[r])
                r += 1
                # currL += 1
            else:
                hm.add(s[r])
                # currL += 1
                r += 1
            maxL = max(maxL, r - l)
        print(hm)
        return maxL