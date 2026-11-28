class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f_map={}
        for i in range(len(nums)):
            f_map[nums[i]]=f_map.get(nums[i],0)+1

        s_map=sorted(f_map, key=f_map.get, reverse=True)
        return s_map[:k]    