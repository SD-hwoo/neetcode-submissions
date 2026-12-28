class Solution:
    def countSubstrings(self, s: str) -> int:
        if len(s) == 1:
            return 1
        if len(s) == 2:
            if s[0] == s[1]:
                return 3
            return 2
        
        seen = []
        border = 0
        while border < len(s):
            seen.append(s[border])
            # Check even length first?
            l = border
            r = l + 1
            center = l
            while r < len(s):
                if s[l] == s[r]:
                    # Risk r+1 out of index?
                    if r == len(s) - 1:
                        seen.append(s[l:])
                    else:
                        seen.append(s[l:r+1])
                    if l == 0:
                        break
                    else:
                        l -= 1
                        r += 1
                else:
                    break
                    # l = center + 1
                    # center += 1
                    # r = l + 1

            # Check odd
            l = border
            r = l + 2
            center = l
            while r < len(s):
                if s[l] == s[r]:
                    # Risk r+1 out of index?
                    if r == len(s) - 1:
                        seen.append(s[l:])
                    else:
                        seen.append(s[l:r+1])
                    if l == 0:
                        break
                    else:
                        l -= 1
                        r += 1
                else:
                    break
                    # l = center + 1
                    # center += 1
                    # r = l + 2
            border += 1
        
        return len(seen)


