class Solution:
    def climbStairs(self, n: int) -> int:
        l2 = 1
        l1 = 1
        for step in range(2, n + 1):
            curr = l1 + l2
            l2 = l1
            l1 = curr
        
        return l1