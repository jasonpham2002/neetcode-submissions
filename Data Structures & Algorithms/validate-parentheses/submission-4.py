class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        law = {
            "]": "[",
            ")" : "(",
            "}": "{"
        }
        balance = 0
        if len(s)==0 or len(s)==1:
            return False
        for i in s:
            if i == "[" or i == "(" or i=="{":
                stack.append(i)
                balance+=1
            elif len(stack) != 0 and law[i] == stack[-1]:
                stack.pop()
                balance-=1
            else:
                return False
        if balance != 0:
                return False
        return True