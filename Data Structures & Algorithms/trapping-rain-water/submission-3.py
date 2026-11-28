class Solution:
    # def findMax(self, s:int,e:int, nums:List[int]) -> int:
    #     maxNum=0
    #     for i in range(s,e):
    #         maxNum=max(maxNum, nums[i])
    #     return maxNum

    def trap(self, height: List[int]) -> int:
        n=len(height)

        # Calculate maxLeft
        maxLeft=[0]*n
        maxLeft[0] = height[0]
        for i in range(n):
            if i>0:
                maxLeft[i]=(max(maxLeft[i-1],height[i]))

        # Calculate maxRight
        maxRight=[0]*n
        maxRight[n-1] = height[n-1]
        for i in range(n-2,-1,-1):
            maxRight[i]=max(maxRight[i+1],height[i])

        result=0

        for i in range(n):
            water=min(maxLeft[i], maxRight[i])-height[i]
            if water > 0:
                result+=water

        return result    