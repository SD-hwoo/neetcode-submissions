class Solution:
    def climbStairs(self, n: int) -> int:
        # So at every step, we have two decisions, either make 1 step or 2 steps
        # Backtracking? DFS?
        # Can we assume that if we just branch out with DFS, every path is unique?

        # If manually doing each step is too expensive computationally,
        # Count how many ways to get to each step, and then add from there on?

        # Fib sequence?
        # To reach the next step, add the last two terms for 1 step and 2 steps?

        result = 0
        pos = 1
        l2 = 0
        l1 = 1
        while pos != n:
            curr = l1 + l2
            l2 = l1
            l1 = curr
            pos += 1

        return l1 + l2