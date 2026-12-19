class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        res=0
        l=0
        hashMap={}
        for r in range(len(nums)):
            hashMap[nums[r]]=hashMap.get(nums[r], 0)+1
            if hashMap.get(0,0)==hashMap.get(1, 0):
                res=(r-l+1)
        if res==0:
            while l<r:
                l+=1
                hashMap[nums[l]]=hashMap.get(nums[l], 0)-1
                if hashMap.get(0,0)==hashMap.get(1, 0):
                    res=(r-l+1)        
        return res        
