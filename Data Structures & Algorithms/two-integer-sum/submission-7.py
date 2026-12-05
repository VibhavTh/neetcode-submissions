class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targets = {}

        for i, x in enumerate(nums):
            guess = target - x
            if guess in targets:
                return [targets[guess], i]
            else:
                targets[x] = i 
        