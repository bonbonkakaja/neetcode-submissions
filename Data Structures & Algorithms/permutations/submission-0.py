'''
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = []
        def dfs(cache, next_allow_index):
            if (next_allow_index > len(nums)):
                return 
            if (sum(cache)== target):
                ret.append(cache.copy())
            elif (sum(cache)> target):
                return
            for i in range(next_allow_index,len(nums)):
                cache.append(nums[i])
                dfs(cache,i) 
                cache.pop()
        nums.sort()
        dfs([],0)
        return ret
        

'''
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ret = [list(t) for t in permutations(nums,len(nums))]
        return ret