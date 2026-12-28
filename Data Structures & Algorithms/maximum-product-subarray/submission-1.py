class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        track = []
        for i in range(len(nums)):
            if len(track) == 0:
                track.append((nums[i], nums[i]))
            else:
                pos, neg = track[i-1]
                product1 = pos * nums[i]
                product2 = neg * nums[i]

                track.append((max(product1, product2, nums[i]), min(product1, product2, nums[i])))
            
        maximum = float('-inf')
        for result in track:
            hi, lo = result
            maximum = max(maximum, hi, lo)
        return maximum
                
                