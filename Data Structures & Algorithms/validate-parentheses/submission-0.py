class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)

        valid = {}
        chars = {
            '(':')',
            '[':']',
            '{':'}'
        }
        stack = []

        opening = ('(','[','{')
        closing = (')',']','}')


        i = 0
        while i < n:
            if s[i] in closing and len(stack) == 0:
                return False
            if s[i] in opening:
                stack.append(s[i])
            else:
                if len(stack) > 0:
                    ele = stack[-1]
                    if chars[ele] == s[i]:
                        stack.pop()
                    else:
                        return False
            i += 1
        if len(stack) == 0:
            return True
        return False