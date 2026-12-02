class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def binary_search(arr, tar):
            l,r = 0, len(arr)-1
            while l<=r:
                mid = (l+r)//2
                if (arr[mid] == tar):
                    return mid
                elif arr[mid]> tar:
                    r = mid-1
                else:
                    l = mid+1
            return -1
        return binary_search(nums, target)
