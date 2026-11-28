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
        for i in range(len(nums)):
            complement=target-nums[i]
            if complement in complement_map:
                return sorted([i,complement_map.get(complement)])
            complement_map[nums[i]]=i
        return []                       