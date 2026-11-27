class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        key = {}
        for i,num in enumerate(nums):
            key[num]=i
        for j in range(0,len(nums)):
            comp = target - nums[j]
            if comp in key and key[comp]!=j:
                return [j, key[comp]]
            

