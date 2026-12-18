class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0:
            return False

        revnum = 0
        original = x

        while x != 0:
            digits = x % 10
            revnum = revnum * 10 + digits
            x = x // 10

        return revnum == original