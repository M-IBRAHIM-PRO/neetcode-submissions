class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums.sort()
        # for start_idx in range(1,len(nums)):
        #     fixed=nums[start_idx]
        #     for i in range(start_idx+1,len(nums)):
        #         if nums[i]==fixed:
        #             return True   
        # return False

        seen={}
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen[nums[i]]=True
        return False                
        