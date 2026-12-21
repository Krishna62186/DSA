class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        mini = float('inf')
        for i in range(len(nums)):
            total = total + nums[i]
            while total >= target:
                mini  = min(mini , i - left + 1)
                total = total - nums[left]
                left = left + 1

        return 0 if mini == float('inf') else mini