class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        water = 0

        l, r = 0, len(height) -1
        leftMax, rightMax = height[l], height[r]

        while l < r:
            if leftMax <= rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                water += leftMax - height[l] if height[l] < leftMax else 0
            
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                water += rightMax - height[r] if height[r] < rightMax else 0

           
    
        return water