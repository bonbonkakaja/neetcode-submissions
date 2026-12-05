class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total, layer):
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(candidates) or total > target:
                return

            # the value in i here should not be equal to the value inside previous index

            cur.append(candidates[i])
            dfs(i+1, cur, total + candidates[i],layer+1)
            cur.pop()
            # this is the place to avoid taking the same number again in a same layer 
            while(i+1 <len(candidates) and candidates[i]==candidates[i+1]):
                i+=1
            # this is i+1 because we literally NEED TO skip those that is same as i and so far we know the i+1 is the cloest one that is not same as i ..
            dfs(i+1 , cur, total, layer+1)

        candidates.sort()
        dfs(0, [], 0,0)
        return res 