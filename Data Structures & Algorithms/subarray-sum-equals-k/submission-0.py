class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum={0:1}
        res, currentSum=0, 0
        for i in range(len(nums)):
            currentSum+=nums[i]
            diff=currentSum-k
            res+=prefixSum.get(diff, 0)
            prefixSum[currentSum]=prefixSum.get(currentSum, 0) +1
        return res    