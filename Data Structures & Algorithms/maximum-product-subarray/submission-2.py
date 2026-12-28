class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        track = []
        maximum = float('-inf')
        for i in range(len(nums)):
            if len(track) == 0:
                track.append((nums[i], nums[i]))
            else:
                pos, neg = track[i-1]
                product1 = pos * nums[i]
                product2 = neg * nums[i]

                track.append((max(product1, product2, nums[i]), min(product1, product2, nums[i])))
            maximum = max(maximum, track[-1][0])
        return maximum