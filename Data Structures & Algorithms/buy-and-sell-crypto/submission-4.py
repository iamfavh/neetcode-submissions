class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        low = prices[0]
        maxProfit = 0
            
        for price in prices:

            if price < low:
                low = price
            
            if maxProfit < (price - low):
                maxProfit = price - low
        
        return maxProfit

            
            
            

