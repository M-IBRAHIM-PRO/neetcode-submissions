class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res=0
        count={}
        l=0
        for r in range(len(s)):
            count[s[r]]=count.get(s[r],0)+1

            # shrink till valid
            while (r-l+1)-max(count.values()) > k: #its lenStr - maxValue > k
                count[s[l]]-=1
                l+=1
            res=max(r-l+1, res)
        return res        