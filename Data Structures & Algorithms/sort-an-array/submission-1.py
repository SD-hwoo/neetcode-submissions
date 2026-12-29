class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def divide(l, r):
            if l == r:
                return nums[l:r+1]
            half = l + ((r - l) // 2)
            lower = divide(l, half)
            upper = divide(half+1, r)
            result = []
            i, j = 0, 0
            while i < len(lower) and j < len(upper):
                if lower[i] < upper[j]:
                    result.append(lower[i])
                    i += 1
                else:
                    result.append(upper[j])
                    j += 1
            if i < len(lower):
                result += lower[i:]
            else:
                result += upper[j:]
            return result
        return divide(0, len(nums)-1)

        