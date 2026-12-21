class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [[p,s] for p,s in zip(position, speed)]
        pair.sort(reverse=True)
        # print(pair)
        stack=[]
        for p,s in pair:
            stack.append((target-p)/s) # speed to react tar
            # print(stack)
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                # print(stack)
                stack.pop() # car having high speed from behind because it will NOT cross the car at front and it has to reach target via speed of the car at front
        return len(stack)        




