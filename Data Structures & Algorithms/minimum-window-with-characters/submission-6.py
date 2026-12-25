class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mapT, mapW= {}, {}
        for char in t:
            mapT[char]=mapT.get(char, 0)+1
        have, need=0, len(mapT)
        l=0
        res=[-1, -1]
        resLen=float("inf")
        for r in range(len(s)):
            mapW[s[r]]=mapW.get(s[r], 0)+1
            if s[r] in mapT and mapW[s[r]]==mapT[s[r]]:
                have+=1

            while have==need:
                if (r-l+1)<resLen:
                    resLen=r-l+1
                    res=[l,r]

                mapW[s[l]] -= 1
                if s[l] in mapT and mapW[s[l]] < mapT[s[l]]:
                    have-=1 
                l += 1               
        return "" if resLen == float("inf") else s[res[0]:res[1]+1]  








