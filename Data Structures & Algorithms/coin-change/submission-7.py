from collections import deque
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # BFS
        q = deque([(0,0)])
        seen = set()
        while q:
            progress, num = q.popleft()

            if progress == amount:
                return num
            
            for coin in coins:
                if (progress + coin > amount):
                    continue
                if (progress + coin) in seen:
                    continue
                seen.add(progress + coin)
                q.append((progress + coin, num + 1))
        return -1