class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        indices = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break

            # avoid duplicate elements
            if i > 0 and nums[i] == nums[i -1]:
                continue

            left, right = i+1, len(nums)-1
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if s < 0:
                    left += 1
                elif s:
                    right -= 1
                else:
                    indices.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    # avoid duplicate elements
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
            
        return indices