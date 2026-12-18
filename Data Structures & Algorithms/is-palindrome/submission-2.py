class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_trimed=""
        for char in s:
            if char.isalnum():
                s_trimed+=char.lower()
        
        l,r=0,len(s_trimed)-1
        while l<=r:
            if s_trimed[l]!=s_trimed[r]:
                return False
            l+=1
            r-=1
        return True        