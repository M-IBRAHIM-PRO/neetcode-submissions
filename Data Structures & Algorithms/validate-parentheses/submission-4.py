class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {"(": ")", "{": "}", "[": "]"}
        
        for i in s:
            if i in mapping:  # If 'i' is an opening bracket
                stack.append(i)
            else:  # If 'i' is a closing bracket
                if not stack or i != mapping[stack.pop()]:
                    return False
                    
        return True if not stack else False