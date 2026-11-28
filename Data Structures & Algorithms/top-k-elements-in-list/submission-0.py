class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map={}
        for i in range(len(nums)):
            freq_map[nums[i]]=freq_map.get(nums[i],0)+1    
        # print(freq_map)    

        # Pick the highest values till k
        sorted_nums = sorted(freq_map, key=freq_map.get, reverse=True)
        return sorted_nums[:k]   