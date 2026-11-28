class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output=[]

        pre=[]
        prefix=1
        pre.append(prefix)
        for i in range(1,len(nums)):
            prefix=prefix*nums[i-1]
            pre.append(prefix)

        suffix = 1
        suf = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            suffix = suffix * nums[i + 1]
            suf[i] = suffix

        for i in range(len(nums)):
            output.append(suf[i]*pre[i])    

        return output    
        