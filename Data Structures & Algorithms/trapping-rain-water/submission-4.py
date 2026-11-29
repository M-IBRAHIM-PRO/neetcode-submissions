class Solution:

    def trap(self, height: List[int]) -> int:
        n=len(height)
        # Calculate maxLeft
        maxLeft=[0]*n
        for i in range(n):
            if i > 0:
                maxLeft[i]=max(maxLeft[i-1], height[i])
        # print(maxLeft)        
        # Calcualte maxRight
        maxRight=[0]*n
        for i in range(n-2, -1, -1):
            maxRight[i]=max(maxRight[i+1],height[i])
        # print(maxRight)

        # Calculate result
        result=0
        for i in range(n):
            water = min(maxLeft[i], maxRight[i]) - height[i]
            if water > 0:
                result+=water

        return result    