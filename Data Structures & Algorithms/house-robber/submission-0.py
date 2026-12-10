class Solution:
    def rob(self, nums: List[int]) -> int:
        # Unlike previous problems we can skip multiple houses now
        # But it wouldn't make sense to skip more than 2 houses because the adjacency rule woulnd't have any play no matter the values of the houses
        # So is the decision to either rob i + 2 or i + 3?
        # So at each house, the total profit is equal to its value plus either the house 2 houses before it or 3 houses before it

        result = 0
        start = len(nums) - 1
        track = dict()
        while start >= 0:
            if start + 3 < len(nums):
                track[start] = nums[start] + max(track[start + 2], track[start + 3])
            elif start + 2 < len(nums):
                track[start] = nums[start] + track[start + 2]
            else:
                track[start] = nums[start]
            start -= 1
        return max(track[0], track.get(1, 0), track.get(2, 0))


