class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_prize=float("+inf")
        max_profit=0

        for i in range(len(prices)):
            min_prize=min(min_prize,prices[i])
            max_profit=max(max_profit,prices[i]-min_prize)
        return max_profit        


        