class Solution:
    def checkValidString(self, s: str) -> bool:
        mistakes = []
        stack = []

        for i in range(len(s)):
            ch = s[i]
            if ch == "(":
                stack.append(i)
            elif ch == ")":
                if stack:
                    stack.pop()
                elif len(mistakes) > 0:
                    mistakes.pop()
                else:
                    return False
            else:
                mistakes.append(i)
        
        for par_pos in reversed(stack):
            if mistakes:
                if mistakes[-1] > par_pos:
                    mistakes.pop()
                else:
                    return False
            else:
                return False
        return True