class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Fib again?
        # Two decisions: i + 1 or i + 2
        # Backtracking is an option but it may be expensive to just simulate every path
        current = len(cost) - 1

        best = [float('inf')]*(len(cost) + 1)
        best[len(cost)] = 0
        while current >= 0:
            if current < len(best) - 2:
                best[current] = cost[current] + min(best[current + 1], best[current + 2])
            elif current < len(cost) - 1:
                best[current] = cost[current] + best[current - 1]
            else:
                best[current] = cost[current]
            current -= 1

        return min(best[0], best[1])