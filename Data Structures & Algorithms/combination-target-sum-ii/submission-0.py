class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        path = []        

        def dfs(start, total):
            if total > target:
                return
            
            if total == target:
                if path not in res:
                    res.append(path.copy())
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                path.append(candidates[i])
                dfs(i + 1, total + candidates[i])
                path.pop()
        
        
        dfs(0, 0)
        return res
        