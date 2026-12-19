class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        st = set(sentence)
        if len(st) == 26:
            return True
        else:
            return False    