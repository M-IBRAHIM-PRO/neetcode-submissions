class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashMap = {}
        majority_count = len(nums) // 2

        for num in nums:
            hashMap[num] = hashMap.get(num, 0) + 1
            if hashMap[num] > majority_count:
                return num
