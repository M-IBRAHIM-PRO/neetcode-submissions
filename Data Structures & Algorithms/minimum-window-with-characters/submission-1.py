class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mapT, mapWindow={},{}
        for char in t:
            mapT[char]=mapT.get(char,0)+1    

        res, resLen=[-1,-1],float("inf")
        have,need=0,len(mapT)
        l=0
        for r in range(len(s)):
            char=s[r]
            mapWindow[char]=mapWindow.get(char,0)+1

            if char in mapT and mapWindow[char]==mapT[char]:
                have+=1

            while have==need:
                if (r-l+1)<resLen:
                    resLen=r-l+1
                    res=[l,r]

                mapWindow[s[l]]-=1
                if s[l] in mapT and mapWindow[s[l]]<mapT[s[l]]:
                    have-=1
                l+=1
        return s[res[0] : res[1]+1]  if resLen != float("inf") else ""                

        