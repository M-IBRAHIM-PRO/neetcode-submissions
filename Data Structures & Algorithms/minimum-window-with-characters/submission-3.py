class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mapT, mapW={}, {}
        for i in t:
            mapT[i]= mapT.get(i, 0) + 1

        have, need = 0, len(mapT)
        res, resLen = [-1, -1], float("inf")
        l = 0
        for r in range(len(s)):
            char = s[r]
            mapW[char] = mapW.get(char,0) + 1

            if char in mapT and mapW[char] == mapT[char]:
                have+=1

            while have == need:
                if (r-l+1) < resLen:
                    resLen = r-l+1
                    res = [l,r]

                # Shrink the window from left to find the minimum length
                mapW[s[l]]-=1
                if s[l] in mapT and mapW[s[l]] < mapT[s[l]]:
                    have-=1
                l+=1
        print(res, resLen)        
        return "" if resLen == float("inf") else s[res[0]: res[1]+1]        





