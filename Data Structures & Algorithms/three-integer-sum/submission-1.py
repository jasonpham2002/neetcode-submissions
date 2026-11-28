class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        arr = sorted(nums)
        res = []
        for i in range(0, len(nums)):
            if arr[i] > 0:
                return res
            if arr[i] == arr[i-1] and i!=0:
                continue
            l,r = i+1, len(nums)-1
            while l<r:
                curr_sum = arr[l]+arr[r]
                target = -1*arr[i]
                if l > i + 1 and arr[l] == arr[l-1]:
                    l+=1
                    continue
                elif curr_sum == target:
                    res.append([arr[l], arr[r], arr[i]])
                    l += 1
                    r -= 1
                elif curr_sum > target:
                    r-=1
                elif curr_sum < target:
                    l+=1
                # if r<len(arr)-1:
                #     if arr[r] == arr[r+1]:
                #         r-=1
                #         continue
        return res