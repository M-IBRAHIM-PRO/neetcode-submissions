class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre=[]
        prefix=1
        pre.append(prefix)
        for i in range(1,len(nums)):
            prefix=prefix*nums[i-1]
            pre.append(prefix)

        suffix = 1
        for i in range(len(nums) - 2, -1, -1):
            suffix = suffix * nums[i + 1]
            # suf[i] = suffix
            pre[i]=suffix*pre[i]    

        return pre    
        