class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length=0
        hashMap={}
        l=0
        for r in range(len(s)):
            while s[r] in hashMap:
                hashMap[s[l]]-=1
                if hashMap[s[l]]==0:
                    del hashMap[s[l]]
                l+=1
            hashMap[s[r]]=hashMap.get(s[r],0)+1
            if (r-l+1) > length:
                length=r-l+1
        return length        
        