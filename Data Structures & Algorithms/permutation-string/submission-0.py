class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_sorted="".join(sorted(s1))
        n=len(s2)
        l=0
        for r in range(n):
            if (r-l+1)==len(s1):
                s=s2[l:r+1]
                if "".join(sorted(s))==s1_sorted:
                    return True
                l+=1               
        return False            
        