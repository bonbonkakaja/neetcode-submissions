'''
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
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
'''
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        def is_valid(r,c):
            return r>=0 and c>=0 and r<ROWS and c<COLS
        def update(q,r,c):
            if(is_valid(r,c) and grid[r][c]==0):
                return 0
            if(is_valid(r,c) and grid[r][c]==2):
                return 1
            if(is_valid(r,c) and grid[r][c]==1):
                grid[r][c]=2
                #also enqueue them
                q.append([r,c])
                return 1
            
            return 0
        ROWS, COLS = len(grid), len(grid[0])
        # start from each roten grid 
        q=deque()
        number={1:0,2:0,0:0}
        for r in range(ROWS):
            for c in range(COLS):
                number[grid[r][c]]+=1
                if(grid[r][c]==2):
                    q.append([r,c])
                
        timer=-1
        while(len(q)!=0):
            timer+=1
            n=len(q)
            #update n grid
            for i in range(n):
                cur=q.popleft()
                r=cur[0]
                c=cur[1]
                # take the left,right,up,down of r,c
                _l=update(q,r-1,c) 
                _r=update(q,r+1,c) 
                _u=update(q,r,c+1)
                _d=update(q,r,c-1)
        print(timer)
        number2={1:0,2:0,0:0}
        for r in range(ROWS):
            for c in range(COLS):
                number2[grid[r][c]]+=1
        if(number[2]==0 and number[1]==0):
            # nothing to rotten 
            return 0
        if(number2[1]!=0):
            # something un rotten
            return -1
        
        return timer