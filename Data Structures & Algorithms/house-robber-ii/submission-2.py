class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        # First and last house are adjacent
        # Need to skip either 1 house or 2 houses, but any more than 2 is unnecessary
        # At each house, either skip one or skip 2 houses
        # Track in a hash map the profit at each house?
    
        track = dict()
        track2 = dict()

        # But how do we make sure the houses we're choosing are valid?

        for i in range(len(nums)-1):
            if i > 2:
                track[i] = nums[i] + max(track[i-2], track[i-3])
            elif i > 1:
                track[i] = nums[i] + track[i-2]
            else:
                track[i] = nums[i]

        for i in range(1, len(nums)):
            if i > 3:
                track2[i] = nums[i] + max(track2[i-2], track2[i-3])
            elif i > 2:
                track2[i] = nums[i] + track2[i-2]
            else:
                track2[i] = nums[i]       
        print(track)
        print(track2)
        return max(track[len(nums)-2], track[len(nums)-3], track2[len(nums)-1], track2[len(nums)-2])