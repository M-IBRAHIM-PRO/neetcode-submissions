class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_sorted="".join(sorted(s1))
        l=0
        for r in range(len(s2)):
            if (r-l+1)==len(s1):
                s=s2[l:r+1]
                if "".join(sorted(s))==s1_sorted:
                    return True
                else:
                    l+=1    
        return False            