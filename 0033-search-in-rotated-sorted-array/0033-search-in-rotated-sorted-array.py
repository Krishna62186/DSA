class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)-1

        while left <= right:
            mid = (left + right)//2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:  # it checks if the first half is sorted
                if nums[left] <= target  and target <= nums[mid]:    # if target exists in left side 
                    right = mid -1
                else:
                    left = mid + 1
            else:
                if nums[mid] <= target and target <= nums[right]:  # it checks if the right half is sorted
                    left = mid + 1
                else:
                    right = mid - 1
        
        return -1
