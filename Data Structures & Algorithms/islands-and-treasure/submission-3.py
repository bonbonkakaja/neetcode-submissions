'''
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = [[False for _ in range(COLS)] for _ in range(ROWS)]

        def dfs(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                word[i] != board[r][c] or visited[r][c]):
                return False

            visited[r][c] = True
            res = (dfs(r + 1, c, i + 1) or
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))
            visited[r][c] = False
            return res

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        return False

'''

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        '''
        INF=2147483647
        ROWS, COLS = len(grid), len(grid[0])
        visited = [[False for _ in range(COLS)] for _ in range(ROWS)]
        def dfs(r,c):

            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                visited[r][c]):
                    return INF
            if(grid[r][c]==-1):
                return INF
            if(grid[r][c]==0):
                return 0
            visited[r][c] = True
            _r=dfs(r + 1, c ) 
            _l=dfs(r - 1, c) 
            _d=dfs(r, c + 1) 
            _u=dfs(r, c - 1 )
            res=min(_r,_l,_d,_u)+1
            res=min(INF,res)
            visited[r][c] = False
            return res
        for r in range(ROWS):
            for c in range(COLS):
                if(grid[r][c]==INF):
                    grid[r][c]=dfs(r,c)
 1  procedure BFS(G, root) is
 2      let Q be a queue
 3      label root as explored
 4      Q.enqueue(root)
 5      while Q is not empty do
 6          v := Q.dequeue()
 7          if v is the goal then
 8              return v
 9          for all edges from v to w in G.adjacentEdges(v) do
10              if w is not labeled as explored then
11                  label w as explored
12                  w.parent := v
13                  Q.enqueue(w)
        '''
        def is_valid(r,c):
            return r>=0 and c>=0 and r<ROWS and c<COLS
        def update(q,r,c,layer):
            if(is_valid(r,c) and grid[r][c]==INF):
                grid[r][c]=layer
                #also enqueue them
                q.append([r,c])
        INF=2147483647
        ROWS, COLS = len(grid), len(grid[0])
        # start from each gate and make all INF into 1, then enqueue them, and then start from each 1
        q=deque()
        for r in range(ROWS):
            for c in range(COLS):
                if(grid[r][c]==0):
                    q.append([r,c])
        layer=1
        while(len(q)!=0):
            n=len(q)
            #update n grid
            for i in range(n):
                cur=q.popleft()
                r=cur[0]
                c=cur[1]
                # take the left,right,up,down of r,c
                update(q,r-1,c,layer)
                update(q,r+1,c,layer)
                update(q,r,c+1,layer)
                update(q,r,c-1,layer)
            layer+=1
        
            
         
