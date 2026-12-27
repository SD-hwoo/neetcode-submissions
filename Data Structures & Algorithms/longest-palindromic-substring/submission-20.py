class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) < 2:
            return s
        if len(s) < 3:
            if s[0] == s[1]:
                return s
            return s[0]
        
        length = 0
        save_l = -1
        save_r = -1

        # Typical palidnrome checker: two pointers on each side checking if l == r
        # Probably involves two pointers? or sliding window?
        # On every char, need a way to determine if we extend the window or shrink

        # What if we only check the l and r pointers? Since in an existing window, if the extensions of the window are valid then the rest of the window is valid without checking

        # Check even length:
        l = 0
        r = 1
        while r < len(s):
            # print(s[l:r+1])
            # print(l)
            # print(r)
            if s[l] == s[r]:
                if r - l + 1 > length:
                    length = r - l + 1
                    save_l = l
                    save_r = r
                if l == 0:
                    l = (r + l + 1) // 2
                    r = l + 1
                    continue
                else:
                    l -= 1
            else:
                l = (r + l + 1) // 2
                r = l + 1
                continue

            r += 1
        
        # Check odd length:
        l = 0
        r = 2
        while r < len(s):
            # print(s[l:r+1])
            # print(l)
            # print(r)
            if s[l] == s[r]:
                if r - l + 1 > length:
                    length = r - l + 1
                    save_l = l
                    save_r = r
                if l == 0:
                    l = (r + l + 1) // 2
                    r = l + 2
                    continue
                else:
                    l -= 1
            else:
                l = (r + l + 1) // 2
                r = l + 2
                continue
            r += 1
        if length == 0:
            return s[0]
        return s[save_l:save_r+1]
        
