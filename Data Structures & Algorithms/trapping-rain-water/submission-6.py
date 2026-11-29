class Solution:

    def trap(self, height: List[int]) -> int:
        n=len(height)
        # Calculate maxLeft
        maxLeft=[0]*n
        maxLeft[0] = height[0]
        for i in range(n):
            if i > 0:
                maxLeft[i]=max(maxLeft[i-1], height[i])        
        # Calcualte maxRight
        maxRight=[0]*n
        maxRight[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            maxRight[i]=max(maxRight[i+1],height[i])

        # Calculate result
        result=0
        for i in range(n):
            water = min(maxLeft[i], maxRight[i]) - height[i]
            if water > 0:
                result+=water

        return result    