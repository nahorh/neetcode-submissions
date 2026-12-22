class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxL = 0
        L = 0; R = 0
        fre = {}
        n = len(s)
        while R < n:
            wLen = R - L + 1
            fre[s[R]] = fre.get(s[R],0) + 1
            mFre = max(fre.values())
            replacements = wLen - mFre
            if replacements > k:
                fre[s[L]] -= 1
                L += 1
            else:
                maxL = max(maxL, wLen)
            R += 1
        return maxL