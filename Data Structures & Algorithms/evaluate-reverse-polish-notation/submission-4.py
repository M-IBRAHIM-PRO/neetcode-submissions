class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i in range(len(tokens)):
            if tokens[i] == "+":
                a=int(stack.pop())
                b=int(stack.pop())
                stack.append(a+b)
                # print(stack)
            elif tokens[i] =="-":
                a=int(stack.pop())
                b=int(stack.pop())
                stack.append(a-b)
                # print(stack)
            elif tokens[i] =="*":
                a=int(stack.pop()) # Second element
                b=int(stack.pop())
                stack.append(a*b)
                # print(stack)
            elif tokens[i] =="/":
                a=int(stack.pop()) # Second element
                b=int(stack.pop())
                stack.append(int(a/b))
                # print(stack)
            else:
                stack.append(int(tokens[i]))
                # print(stack)
        return stack[0] if stack else 0                    

                    