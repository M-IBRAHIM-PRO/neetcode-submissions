class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        mArea=0
        # for i in range(n):
        #     for j in range(i+1,n):
        #         height=min(heights[i],heights[j])
        #         width=j-i
        #         area=height*width
        #         mArea=max(mArea,area)
        l,r=0,n-1
        while l<r:
            height=min(heights[l],heights[r])
            width=r-l
            area=height*width
            mArea=max(mArea,area) 
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1    

        return mArea
