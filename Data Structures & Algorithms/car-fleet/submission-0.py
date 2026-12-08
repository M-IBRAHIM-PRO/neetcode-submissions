class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        hashMap={}
        for i in range(len(position)):
            t=(target-position[i])/speed[i]
            hashMap[t]=hashMap.get(t,0)+1
        return len(hashMap)   