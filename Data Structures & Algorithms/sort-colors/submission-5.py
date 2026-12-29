class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        r = 0
        b = len(nums) - 1
        i = 0
        while i <= b:
            if nums[i] == 0:
                nums[i], nums[r] = nums[r], nums[i]
                r += 1
            elif nums[i] == 2:
                nums[i], nums[b] = nums[b], nums[i]
                b -= 1
                continue
            i += 1
