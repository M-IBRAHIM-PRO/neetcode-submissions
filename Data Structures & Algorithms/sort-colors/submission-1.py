class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        for i in range(len(nums)):
            isSwaped=False
            for j in range(0, n-i-1):
                if nums[j] > nums[j+1]:
                    nums[j], nums[j+1]=nums[j+1], nums[j]
                    isSwaped=True
            if not isSwaped:
                break
                                
