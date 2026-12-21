class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy1 = prices[0]
        pmax = 0

        for i in range(len(prices)):
            p1 = prices[i] - buy1
            pmax = max(pmax, p1)
            buy1 = min(buy1, prices[i])

        return pmax