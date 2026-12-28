class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []
        def dfs(i, total):
            if total > target or i == len(candidates):
                return
            
            if total == target:
                res.append(path.copy())
                return
            
            #choosing candidates[i]
            path.append(candidates[i])
            dfs(i, total + candidates[i])

            #add another candidates[i]
            

            #move i and start again
            val = path.pop()
            dfs(i + 1, total)
        

        dfs(0, 0)
        return res

