class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Add close when close < open
        # Add open when open < n
        # Stop when close == open == n
        # stack = []
        # res = []

        # def backTrack(openN, closeN):
        #     if openN==closeN==n:
        #         res.append("".join(stack))
        #         return

        #     if openN < n :
        #         stack.append("(")
        #         backTrack(openN+1, closeN)
        #         stack.pop()

        #     if closeN < openN :
        #         stack.append(")")
        #         backTrack(openN, closeN+1)
        #         stack.pop()
        # backTrack(0,0)
        # return res   

        res=[]
        stack=[]
        def backTrack(openN, closeN):
            if (openN==closeN==n):
                res.append("".join(stack))
                return
            if openN < n:
                stack.append("(")
                backTrack(openN+1, closeN)
                stack.pop()
            if closeN < openN:
                stack.append(")")
                backTrack(openN, closeN+1)
                stack.pop()
        backTrack(0,0)        
        return res     
