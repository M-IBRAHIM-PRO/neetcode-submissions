class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            fixed=i
            for j in range(len(nums)):
                if j==i:
                    continue
                if nums[fixed]+nums[j]==target:
                    return [fixed,j]
        return []                