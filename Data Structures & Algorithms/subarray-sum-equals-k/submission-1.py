class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0 
        prefixSum = {0:1} # (sum, count)
        cSum=0
        for n in nums:
            cSum+=n
            diff = cSum - k
            if diff in prefixSum:
                res+=prefixSum[diff]
            prefixSum[cSum]=prefixSum.get(cSum, 0) + 1
        return res        
