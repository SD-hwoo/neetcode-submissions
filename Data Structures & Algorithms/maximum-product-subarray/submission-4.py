class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        track = []
        maximum = float('-inf')
        prev_hi = nums[0]
        prev_lo = nums[0]
        for i in range(1, len(nums)):
            product1 = prev_hi * nums[i]
            product2 = prev_lo * nums[i]

            prev_hi, prev_lo = max(product1, product2, nums[i]), min(product1, product2, nums[i])
            maximum = max(maximum, prev_hi)
        maximum = max(maximum, prev_hi)
        return maximum