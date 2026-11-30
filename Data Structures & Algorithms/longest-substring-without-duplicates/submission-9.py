class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        maxlen = 0

        if len(s)==1:
            return 1
        currstrmap = {}
        for end in range(0, len(s)+1):
            maxlen = max(len(s[start:end]), maxlen)
            if end>=len(s):
                continue
            if s[end] in s[start:end]:
                start = currstrmap[s[end]] + 1
            # if end == len(s)-1:
            #     maxlen = max(len(s[start:]), maxlen)
            # else:
            

            currstrmap[s[end]] = end
        return maxlen