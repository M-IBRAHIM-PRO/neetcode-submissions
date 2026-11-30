class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {')':'(', ']':'[', '}': '{'}
        stack=[]
        for char in s:
            if char in mapping.keys():  # Closing bracket
                if not stack or stack[-1] != mapping[char]:
                    return False  # Mismatch or no matching opener
                stack.pop()
            else:  # Opening bracket
                stack.append(char)
        return len(stack)==0        