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
                    stack.append((y, x))
                    if board[y][x] == 'O':
                        board[y][x] = 'S'
                if x == 0 or x == cols - 1:
                    stack.append((y, x))
                    if board[y][x] == 'O':
                        board[y][x] = 'S'

        while stack:
            # Only validated cells should be in stack, 
            # but cells can be checked multiple times to be validated
            y, x = stack.popleft()
            if board[y][x] != 'S':
                continue
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 1 <= ny < rows - 1 and 1 <= nx < cols - 1:
                    if board[ny][nx] == 'O':
                        board[ny][nx] = 'S'
                        stack.append((ny,nx))

        for y in range(0, rows):
            for x in range(0, cols):
                if board[y][x] == 'S':
                    board[y][x] = 'O'
                elif board[y][x] == 'O':
                    board[y][x] = 'X'
            
            

