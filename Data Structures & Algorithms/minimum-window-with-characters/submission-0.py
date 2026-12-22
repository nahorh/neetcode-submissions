class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
            
        n = len(s)
        ans = ""

        required = {}
        for x in t:
            required[x] = required.get(x,0) + 1
        print(required)
        formed = 0

        l = 0; r = 0
        hm = {}

        while r < n:
            hm[s[r]] = hm.get(s[r],0) + 1
            if s[r] in required and hm[s[r]] == required[s[r]]:
                    formed += 1
            while formed == len(required):
                if len(ans) > (r - l + 1) or ans == "":
                    ans = s[l:r + 1]
                if s[l] in required and hm[s[l]] == required[s[l]]:
                    formed -= 1
                hm[s[l]] -= 1
                l += 1
            r += 1
        return ans