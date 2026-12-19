class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res=[]
        l=0
        p_sorted="".join(sorted(p))
        for r in range(len(s)):
            if (r-l+1)==len(p):
                s_trim=s[l:r+1]
                if "".join(sorted(s_trim))==p_sorted:
                    res.append(l)
                l+=1
        return res        


