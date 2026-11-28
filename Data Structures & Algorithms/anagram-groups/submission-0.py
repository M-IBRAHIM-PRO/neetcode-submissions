class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map={}
        for i in range(len(strs)):
            element_sorted="".join(sorted(strs[i]))
            if element_sorted in hash_map:
                hash_map[element_sorted].append(strs[i])
            else:    
                hash_map[element_sorted]=[strs[i]]
        return list(hash_map.values())        
        