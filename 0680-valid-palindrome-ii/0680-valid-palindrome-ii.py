class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        while left < right:
            if s[left] != s[right]:
                return  self.ispal(s , left+1 , right) or self.ispal(s ,left , right-1)
            left =left +1
            right = right - 1

        return True
    def ispal(self, s: str , left:int  , right:int) -> bool:    
            while left < right:
                if s[left] != s[right]:
                    return False
                left = left +1 
                right = right -1
            return True        
