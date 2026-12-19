class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        arr  = [False]*26
        for i in sentence:
            index = ord(i) - ord('a')
            arr[index] = True
        return all(arr)    