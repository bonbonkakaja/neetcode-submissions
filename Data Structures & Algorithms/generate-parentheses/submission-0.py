class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]

        def dfs(cur,usedL,usedR):
            if(usedL == n and usedR == n):
                res.append(cur)
            if usedL <n:
                cur+='('
                dfs(cur,usedL+1,usedR) 
                cur=cur[:-1]
            if usedR <n and usedR<usedL:
                cur+=')'
                dfs(cur,usedL,usedR+1)
                cur=cur[:-1]
        dfs("",0,0)
        return res


            
            

        
