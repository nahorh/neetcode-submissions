class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c for c in s if c.isalnum()).lower()
        n = len(s)
        m = n // 2
        if n % 2 == 1:
            l = m - 1
            r = m + 1
        else:
            l = m - 1
            r = m
        while l >=0 and r < n:
            if s[l] != s[r]:
                return False
            l -= 1
            r += 1
        return True