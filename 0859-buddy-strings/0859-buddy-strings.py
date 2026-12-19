class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(goal) != len(s):
            return False
        
        if s == goal:
            return len(set(s)) < len(s)
        
        i = 0
        j = len(s) - 1

        diff = []
        for i  in range(len(s)):
            if s[i] != goal[i]:
                diff.append(i)

        if len(diff) != 2:
            return False

        i , j = diff    

        return s[i] == goal[j]  and s[j] == goal[i]
