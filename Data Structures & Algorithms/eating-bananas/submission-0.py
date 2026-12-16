import math
from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = max(piles)
        for i in range(1, max(piles) + 1):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / i)
            if hours <= h:
                return i  # Since i increases from 1, the first valid i is the minimum
        return k
