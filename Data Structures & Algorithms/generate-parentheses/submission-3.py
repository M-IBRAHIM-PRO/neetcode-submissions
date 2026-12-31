class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        stack=[]
        def backTrack(closeN, openN):
            # If ( is less than n then add it
            # If ) is less than ( then add it
            # ( = ) = n then return the result
            if closeN==openN==n:
                res.append("".join(stack))
                return
            if openN < n:
                stack.append("(")
                backTrack(closeN, openN+1)
                stack.pop()  
            if closeN < openN:
                stack.append(")")
                backTrack(closeN+1, openN)
                stack.pop()
        backTrack(0,0)    
        return res
