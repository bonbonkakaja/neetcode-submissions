class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ret =[]
        def dfs(res,j):
            if(j>=len(nums)):
                ret.append(res.copy())
                return 
            res.append(nums[j])
           
            dfs(res,j+1)
            res.pop()
            dfs(res,j+1)
           
        dfs([],0)
        return ret



        