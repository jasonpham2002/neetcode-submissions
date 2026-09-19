class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duppcheck = {}
        for i in nums:
            if i not in duppcheck:
                duppcheck[i] = 1
            else:
                 return True
        return False