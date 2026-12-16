class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res  

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            # 1. Move j forward until we hit the '#' delimiter
            while s[j] != "#":
                j += 1
            
            # 2. Everything between i and j is the string's length
            length = int(s[i:j])
            
            # 3. Extract the exact substring starting right after '#'
            start = j + 1
            end = start + length
            res.append(s[start:end])
            
            # 4. Jump i directly to the start of the next encoded block
            i = end

        return res
