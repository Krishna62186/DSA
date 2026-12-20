class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        count = 0
        maxi = 0

        for  i in s:
            if i-1  not in s:
                current = i
                count = 1
                while current + 1 in s:
                    count = count + 1
                    current = current + 1
            maxi = max(maxi ,count)

        return maxi    
