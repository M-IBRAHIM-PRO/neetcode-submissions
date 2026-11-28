class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False

        # s_sorted=sorted(s)
        # t_sorted=sorted(t)
        # return s_sorted==t_sorted

        s_sorted={}
        t_sorted={}

        for i in range(len(s)):
            s_sorted[s[i]]=s_sorted.get(s[i],0)+1
            t_sorted[t[i]]=t_sorted.get(t[i],0)+1
        return s_sorted==t_sorted     

