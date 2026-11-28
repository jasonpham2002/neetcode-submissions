class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for string in strs:
            count = [0] * 26
            for letter in string:
                count[ord(letter) - ord("a")]+=1
            res[tuple(count)].append(string)
        result = []
        for key,value in res.items():
            result.append(value)
        return result