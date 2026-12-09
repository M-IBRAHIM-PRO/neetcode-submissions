class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            while stack and a < 0 and stack[-1] > 0:
                diff = a + stack[-1]
                if diff < 0: # If diff is -ve means that left asteroid is greater so, +ve ast is exploded
                    stack.pop()
                elif diff > 0: # If diff is +ve then left asteroid is exploded
                    a=0
                else: # If 0 then both explodes
                    a=0
                    stack.pop()
            if a!=0:
                stack.append(a)
        return stack                        