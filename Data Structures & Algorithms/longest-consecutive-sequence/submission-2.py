class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return len(nums)

        nums.sort()
        # print(nums)
        count=1
        longest=1
        for i in range(1,len(nums)):
            if nums[i]==(nums[i-1]+1):
                count+=1
                longest=max(longest,count)
            elif nums[i]!=nums[i-1]:
                count=1    
        # print(count)
        return longest
        