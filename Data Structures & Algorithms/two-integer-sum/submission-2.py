class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(len(nums)):
        #     fixed=i
        #     for j in range(len(nums)):
        #         if j==i:
        #             continue
        #         if nums[fixed]+nums[j]==target:
        #             return [fixed,j]
        # return [] 

        complement_map={}
        for i,n in enumerate(nums):
            diff=target-n
            if diff in complement_map:
                return [complement_map[diff], i]
            complement_map[n]=i
        return [-1, -1]                       