class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        mArea=0
        l,r=0,n-1
        while l < r:
            h=min(heights[l], heights[r])
            w=r-l
            area=h*w
            mArea=max(mArea, area)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1    
        return mArea
        
