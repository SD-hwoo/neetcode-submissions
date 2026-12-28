class Solution:
    def countSubstrings(self, s: str) -> int:
        if len(s) == 1:
            return 1
        if len(s) == 2:
            if s[0] == s[1]:
                return 3
            return 2
        
        count = 0
        border = 0
        while border < len(s):
            count += 1
            # Check even length first?
            l = border
            r = l + 1
            center = l
            while r < len(s):
                if s[l] == s[r]:
                    count += 1
                    if l == 0:
                        break
                    else:
                        l -= 1
                        r += 1
                else:
                    break

            # Check odd
            l = border
            r = l + 2
            while r < len(s):
                if s[l] == s[r]:
                    count += 1
                    if l == 0:
                        break
                    else:
                        l -= 1
                        r += 1
                else:
                    break
            border += 1
        
        return count


