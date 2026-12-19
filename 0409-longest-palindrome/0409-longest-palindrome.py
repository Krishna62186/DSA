class Solution:
    def longestPalindrome(self, s: str) -> int:
        mp =  {}
        for i in range (len(s)):
            mp[s[i]] = mp.get(s[i] , 0)+1

        longest = 0
        odd = False

        for char , freq in mp.items():
            if freq % 2 == 0:
                longest = longest + freq
            else:
                longest = longest + freq-1
                odd = True

        if odd:
            longest = longest + 1

        return longest        