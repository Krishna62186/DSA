class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        zerocount = 0
        ans = 0
        left = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                zerocount = zerocount + 1

            while zerocount > k:
                
                if nums[left] == 0:
                    zerocount = zerocount -1
                left = left + 1
            ans = max(ans , i - left + 1)
        return ans