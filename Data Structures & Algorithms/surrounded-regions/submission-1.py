'''
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):
            if (r < 0 or r == ROWS or c < 0 or
                c == COLS or grid[r][c] == 0 or
                (r, c) in visit
            ):
                return 0
            visit.add((r, c))
            return (1 + dfs(r + 1, c) +
                        dfs(r - 1, c) +
                        dfs(r, c + 1) +
                        dfs(r, c - 1))

        area = 0
        for r in range(ROWS):
            for c in range(COLS):
                area = max(area, dfs(r, c))
        return area
'''
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        ROWS, COLS = len(board), len(board[0])
        def dfs(r,c):
            
            if (r < 0 or r == ROWS or c < 0 or
                c == COLS or board[r][c] == 'X' or board[r][c]=='#'
            ):
                return
            if board[r][c]=='O':
                board[r][c]='#'
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)    
            dfs(r,c+1)
        for r in range(ROWS):
            for c in range(COLS):
                if(r==0 or c==0 or r==ROWS-1 or c==COLS-1):
                    dfs(r,c)
        for r in range(ROWS):
            for c in range(COLS):
                if( board[r][c]=='O'):
                    board[r][c]='X'
                if (board[r][c]=='#'):
                    board[r][c]='O'


        