class Solution:
    def countSubstrings(self, s: str) -> int:
        if len(s) == 1:
            return 1
        if len(s) == 2:
            if s[0] == s[1]:
                return 3
            return 2
        
        seen = []
        count = 0
        border = 0
        while border < len(s):
            # seen.append(s[border])
            count += 1
            # Check even length first?
            l = border
            r = l + 1
            center = l
            while r < len(s):
                if s[l] == s[r]:
                    # Risk r+1 out of index?
                    if r == len(s) - 1:
                        # seen.append(s[l:])
                        count += 1
                    else:
                        # seen.append(s[l:r+1])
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
            center = l
            while r < len(s):
                if s[l] == s[r]:
                    # Risk r+1 out of index?
                    if r == len(s) - 1:
                        # seen.append(s[l:])
                        count += 1
                    else:
                        # seen.append(s[l:r+1])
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


