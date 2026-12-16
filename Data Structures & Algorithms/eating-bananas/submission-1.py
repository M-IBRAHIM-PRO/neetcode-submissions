import math
from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        res = right

        while left <= right:
            k = (left + right) // 2
            hours = 0
            
            for pile in piles:
                hours += math.ceil(pile / k)
            
            if hours <= h:
                # k works! Record it and try to find an even slower speed
                res = k
                right = k - 1
            else:
                # Too slow, Koko needs to eat faster
                left = k + 1

        return res
