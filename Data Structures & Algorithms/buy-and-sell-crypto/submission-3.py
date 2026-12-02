class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        maxProfit=0
        # for i in range(n-1):
        #     profit=0
        #     for j in range(i+1,n):
        #         profit=prices[j]-prices[i]
        #         maxProfit=max(maxProfit,profit)

        l,r=0,0
        for r in range(n):
            if prices[l]<prices[r]:
                profit=prices[r]-prices[l]
                maxProfit=max(maxProfit, profit)
            else:    
                l=r    
        return maxProfit 


        