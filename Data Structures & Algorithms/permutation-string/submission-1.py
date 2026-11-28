class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # 1. liding window of size len(s1) Approch O(n), O(1)
        # s1_sorted="".join(sorted(s1))
        n=len(s2)
        l=0
        # for r in range(n):
        #     if (r-l+1)==len(s1):
        #         s=s2[l:r+1]
        #         if "".join(sorted(s))==s1_sorted:
        #             return True
        #         l+=1               
        # return False

        # 2. Hashmaps of comparison of strings
        s1_map={}
        for i in range(len(s1)):
            s1_map[s1[i]]=s1_map.get(s1[i],0)+1

        s2_map={}
        for r in range(n):
            s2_map[s2[r]]=s2_map.get(s2[r],0)+1
            if (r-l+1)==len(s1):
                if s1_map==s2_map:
                    return True
                s2_map[s2[l]]=s2_map.get(s2[l],0)-1
                if s2_map[s2[l]]==0:
                    del s2_map[s2[l]]
                l+=1    
            
        return False                      
        