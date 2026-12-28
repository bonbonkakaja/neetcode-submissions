'''
        ROWS, COLS = len(board), len(board[0])
        def dfs(r,c):
            
            if (r < 0 or r == rows or c < 0 or
                c == cols or board[r][c] == 'x' or board[r][c]=='#'
            ):
                return
            if board[r][c]=='O':
                board[r][c]='#'
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)    
            dfs(r,c+1)
'''
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''
        

        '''
        rows, cols = len(heights), len(heights[0])
        p=set()
        a=set()
        def dfs(r,c,v):

            if (r < 0 or r == rows or c < 0 or
                c == cols or (r,c) in v
            ):
                return
            v.add((r,c))
            if( r==0 or c==0):
                p.add((r,c))
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if(nr < 0 or nr == rows or nc < 0 or nc == cols):
                    continue
                
                if( heights[nr][nc]>=heights[r][c] ):
                   
                    dfs(nr,nc,v)
        def dfs_a(r,c,v):

            if (r < 0 or r == rows or c < 0 or
                c == cols or (r,c) in v
            ):
                return
            v.add((r,c))
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if(nr < 0 or nr == rows or nc < 0 or nc == cols):
                    continue
                
                if( heights[nr][nc]>=heights[r][c] ):
                    dfs(nr,nc,v)
      
        for r in range(rows):
            for c in range(cols):
                if(r==0 or c==0):
                    dfs(r,c,p)
       
        for r in range(rows):
            for c in range(cols):
                if (r==rows-1 or c==cols-1):
                    dfs_a(r,c,a)
      
        s=a & p
        return  [list(x) for x in s]

