class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        freq = {}
        left = 0
        maxi = 0

        for i in range(len(fruits)):
            freq[fruits[i]] = freq.get(fruits[i] , 0)+1

            if len(freq) > 2:
                freq[fruits[left]] -= 1

                if freq[fruits[left]] ==0:
                    del freq[fruits[left]]
                left = left + 1
            
            maxi = max(maxi , i - left + 1)

        return maxi