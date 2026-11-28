class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set=set(nums)
        longest=0
        for num in nums:
            # Find starting point of the sequence
            if num-1 not in nums_set: 
                # Count till the sequnce continues
                length=0
                while num+length in nums_set:
                    length+=1
                longest=max(longest,length)    

        return longest        

        