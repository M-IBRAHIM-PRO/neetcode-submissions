class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        # for i in range(len(prices)-1):
        #     for j in range(i+1,len(prices)):
        #         p=prices[j]-prices[i]
        #         profit=max(profit, prices[j]-prices[i])
        #         print(profit, prices[j], prices[i])

        minBuy=[0]*len(prices)
        minBuy[0]=prices[0]
        for i in range(1, len(prices)):
            minBuy[i]=min(minBuy[i-1], prices[i])
        # print(minBuy) 

        for i in range(len(prices)):
            profit=max(profit, prices[i]-minBuy[i])   

        return profit