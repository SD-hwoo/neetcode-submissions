class Solution:
    def numDecodings(self, s: str) -> int:
        # Leading 0 is an invalid code?
        if s[0] == '0':
            return 0

        # For every digit, you only have to account for i, and i + 1
        # 0 is invalid so Anytime i == '0' we can skip
        codes = dict()
        track = dict()

        for i in range(1, 27):
            codes[str(i)] = chr(ord('A') + i - 1)

        def branch(i):
            nonlocal track
            if i in track:
                return track[i]
            if i > len(s)-1:
                return 1
            if i == len(s) - 1:
                if s[i] == '0':
                    return 0
                return 1

            if s[i] == '0':
                return 0


            if str(s[i] + s[i+1]) in codes:
                track[i] = branch(i+1) + branch(i + 2)
            else:
                track[i] = branch(i+1)
            return track[i]
        return branch(0)
        
