class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        arr = sorted(nums)
        res = []
        for i in range(0, len(nums)):
            if arr[i] > 0:
                break
            if arr[i] == arr[i-1] and i!=0:
                continue
            l,r = i+1, len(nums)-1
            while l<r:
                curr_sum = arr[l]+arr[r] + arr[i]
                if curr_sum == 0:
                    res.append([arr[l], arr[r], arr[i]])
                    l += 1
                    r -= 1
                    while l<r and arr[l]==arr[l-1]:
                        l+=1
                elif curr_sum > 0:
                    r-=1
                elif curr_sum < 0:
                    l+=1
        return res