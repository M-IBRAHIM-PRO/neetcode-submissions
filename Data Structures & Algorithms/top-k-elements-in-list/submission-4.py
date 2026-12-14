class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap={}
        for num in nums:
            freqMap[num]=freqMap.get(num,0)+1
        # print(freqMap)
        freqMap=sorted(freqMap, key=freqMap.get, reverse=True)
        # print(freqMap)
        # print(freqMap[:k])
        return freqMap[:k]