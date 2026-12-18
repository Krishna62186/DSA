class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        total = 0

        for i in range (2*n-1):
            l = i//2
            r = l + i%2

            while l>=0 and r<n and s[l] == s[r]:
                total = total + 1
                l = l-1
                r = r+1

        return total