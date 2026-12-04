class Solution:
    def isValid(self, s: str) -> bool:
        m={"(":")", "{":"}","[":"]"}
        stack=[]
        for char in s:
            if char in m.keys():
                stack.append(char)
            else:
                if not stack or char!=m[stack[-1]]:
                    return False
                stack.pop()    
        return not stack                