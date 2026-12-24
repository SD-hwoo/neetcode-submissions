class Solution:
    def checkValidString(self, s: str) -> bool:
        mistakes = []
        stack = []

        for i in range(len(s)):
            ch = s[i]
            if ch == "(":
                stack.append((ch, i))
            elif ch == ")":
                if stack:
                    stack.pop()
                elif len(mistakes) > 0:
                    mistakes.pop()
                else:
                    return False
            else:
                mistakes.append(i)
        
        for i in range(len(stack)):
            par_pos = stack[i][1]
            found = False
            for ast in mistakes:
                if ast > par_pos:
                    mistakes.remove(ast)
                    found = True
                    break
            if not found:
                return False
        return True