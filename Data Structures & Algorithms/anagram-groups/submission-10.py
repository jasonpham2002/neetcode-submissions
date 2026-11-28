class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anargs = {}
        for i in range(0, len(strs)):
            sort = "".join(sorted(strs[i]))
            if sort in anargs:
                anargs[ sort ].append( strs[i] )
            else:
                anargs[ sort ] = [strs[i]]
        result = []
        for key,value in anargs.items():
            result.append(value)
        return result