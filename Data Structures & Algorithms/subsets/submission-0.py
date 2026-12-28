class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []

        def search(i, path):
            if i == len(nums):
                res.append(list(path))
                return

            path.append(nums[i])
            search(i + 1, path)
            path.pop()
            search(i + 1, path)
        
        search(0, path)
        return res
        