class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maxi = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count = count + 1
                maxi = max(count , maxi)
            else:
                count = 0
        
        return maxi