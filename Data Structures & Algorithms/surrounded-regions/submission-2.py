from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # Maybe some set to track cells of a region?
        # Recursively check each possible path
        # Finding one connection to the edge has to validate the whole region

        # Or
        # Start from the edges, assume they are all validated
        # Work inwards, if adjacent cells are the same symbol, they're valid, if not?

        # Corners don't need to be branch sources

        rows = len(board)
        cols = len(board[0])
        
        stack = deque([])

        for y in range(rows):
            for x in range(cols):
                if y == 0 or y == rows - 1:
                    if x == 0 or x == cols - 1:
                        continue
                    stack.append((y, x))
                if x == 0 or x == cols - 1:
                    stack.append((y, x))

        seen = set()

        while stack:
            # Only validated cells should be in stack, 
            # but cells can be checked multiple times to be validated
            y, x = stack.popleft()
            if (y,x) in seen:
                continue
            seen.add((y,x))
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 1 <= ny < rows - 1 and 1 <= nx < cols - 1:
                    if board[ny][nx] == board[y][x]:
                        stack.append((ny,nx))
        
        seen.add((0,0))
        seen.add((0, cols - 1))
        seen.add((rows - 1, 0))
        seen.add((rows - 1, cols - 1))
        for y in range(rows):
            for x in range(cols):
                if (y,x) not in seen:
                    board[y][x] = 'X'
            
            

