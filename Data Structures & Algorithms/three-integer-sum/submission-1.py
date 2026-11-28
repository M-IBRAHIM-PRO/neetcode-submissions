class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        res=[]
        for i,a in enumerate(nums):
            if i>0 and a == nums[i-1]:
                continue
            l,r=i+1,n-1
            while l < r:
                s=nums[l]+nums[r]
                if s==-a:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1                    
                elif s<-a:
                    l+=1
                elif s>-a:
                    r-=1  
        return res                  
