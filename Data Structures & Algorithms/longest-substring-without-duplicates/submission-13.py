class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        maxlen = 0

        if len(s)==1:
            return 1
        currstrmap = {}
        for end in range(0, len(s)):
            if s[end] in currstrmap:
                start = max(currstrmap[s[end]] + 1,start)
            # if end == len(s)-1:
            #     maxlen = max(len(s[start:]), maxlen)
            # else:
            

            currstrmap[s[end]] = end
            maxlen = max(end-start+1, maxlen)

        return maxlen