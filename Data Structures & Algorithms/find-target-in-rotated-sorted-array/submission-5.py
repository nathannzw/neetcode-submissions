class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target: # normal base case
                return mid
            
            # check which side is sorted
            elif nums[l] <= nums[mid]: # left is sorted
                if target > nums[mid] or target < nums[l]: # target not in this sorted side
                    l = mid + 1 # move to disjointed right side
                else: # target is in, continue normal binary search 
                    r = mid - 1

            else: # right is sorted
                if target < nums[mid] or target > nums[r]: # target not in this sorted side
                    r = mid - 1
                else: # target is in continue normal binary search
                    l = mid + 1 
                    
        return -1