class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        minBuy=[0]*len(prices)
        minBuy[0]=prices[0]
        for i in range(1,len(prices)):
            minBuy[i]=min(minBuy[i-1], prices[i])

        for i in range(len(prices)):
            profit=max(profit, prices[i]-minBuy[i])    

        return profit        


        