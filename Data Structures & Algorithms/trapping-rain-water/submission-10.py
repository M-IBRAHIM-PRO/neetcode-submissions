class Solution:
    def trap(self, height: List[int]) -> int:
        pre=[0]*len(height)
        pre[0]=height[0]
        for i in range(1,len(height)):
            pre[i]=max(pre[i-1], height[i])

        sur=[0]*len(height)
        sur[len(height)-1]=height[len(height)-1]
        for i in range(len(height)-2, -1, -1):
            sur[i]=max(sur[i+1], height[i])
            
        area=0    
        for i in range(len(height)):
            a=(min(pre[i], sur[i]))-height[i]
            if a > 0:
                area+=a
        return area    