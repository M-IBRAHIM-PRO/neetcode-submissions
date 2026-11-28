class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map={}
        for i in range(len(strs)):
            str_sorted="".join(sorted(strs[i]))
            if str_sorted in hash_map:
                hash_map[str_sorted].append(strs[i])
            else:
                hash_map[str_sorted]=[strs[i]]     
        return list(hash_map.values())       

        