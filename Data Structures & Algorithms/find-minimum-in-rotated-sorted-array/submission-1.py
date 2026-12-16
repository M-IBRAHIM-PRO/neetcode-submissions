class Solution:
    def findMin(self, nums: List[int]) -> int:
        # minNum=float("inf")
        # for num in nums:
        #     minNum=min(minNum, num)
        # print(minNum)
        # return minNum
        res = nums[0]
        l, r = 0, len(nums)-1

        while l <=r:
            # Array is sorted, left most is minimum
            if nums[l] < nums[r]:
                res=min(res, nums[l])
                break  
            # Array is rotated   
            m = (l+r)//2
            res=min(res, nums[m])
            if nums[l]<= nums[m]:
                l=m+1
            else:
                r=m-1
        return res            