class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # pair =[[p,s] for p,s in zip(position,speed)]
        # pair.sort(reverse=True)
        # stack = []
        # for p,s in pair:
        #     stack.append((target-p)/s)
        #     if len(stack) >=2 and stack[-1] <= stack[-2]:
        #         stack.pop()
        # return len(stack)

        array = []
        for i in range(len(position)):
            # Calculate time to reach
            t=(target-position[i])/speed[i]
            array.append(t)
        array.sort(reverse=True)

        for i in range(1, len(array)):
            if array[i]>=array[i-1]:
                array.remove(array[i-1])   
        print(array) 
        return len(array)    


