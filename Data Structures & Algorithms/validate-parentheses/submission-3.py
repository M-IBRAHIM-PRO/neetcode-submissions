class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        maping={"(":")", "{":"}", "[":"]"} 
        for i in s:
            if i == "(" or i == "{" or i == "[":
                stack.append(i)
            else:
                if not i in maping[stack.pop()]:
                    return False
        return True if not stack else False                              