class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        cur = last = 0
        for i in s:
            if i == " ":
                cur = 0
            else :
                cur += 1
                last = cur
        return last            