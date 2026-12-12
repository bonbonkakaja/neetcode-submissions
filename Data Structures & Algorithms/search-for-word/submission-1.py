class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n=len(board)
        m=len(board[0])
        used = [[0] * m for _ in range(n)]

        def dfs(cur,i,j,used):
            #
            if(not used[i][j]):
                cur+=board[i][j]
                used[i][j]=1
                if(cur==word):
                    return True
                up=False
                down=False
                left=False
                right=False
                # up
                if(i-1>=0 and used[i-1][j]==0):
                    
                    up=dfs(cur,i-1,j,used)
                # down
                if(i+1<n and used[i+1][j]==0):
                    down=dfs(cur,i+1,j,used)

                if(j-1>=0 and used[i][j-1]==0):
                    left=dfs(cur,i,j-1,used)
                if(j+1<m and used[i][j+1]==0):
                    right= dfs(cur,i,j+1,used)
                used[i][j]=0
            return up or down or left or right
           
        for i in range(n):
            for j in range(m):
                used = [[0] * m for _ in range(n)]
                res=dfs("",i,j,used)
                if(res):
                    return True
        return False

        