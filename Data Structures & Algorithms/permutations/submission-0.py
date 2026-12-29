class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans, sol = [], []
        visited = set()

        def dfs():
            if len(sol) == len(nums):
                ans.append(sol.copy())
                return

            
            for x in nums:
                if x not in sol:
                    sol.append(x)
                    dfs()
                    sol.pop()

        dfs()
        return ans