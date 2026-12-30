class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        if len(prices) <= 1:
            return 0

        res = 0

        left, right = 0, 1
        while right < len(prices):
            
            profit = prices[right] - prices[left]

            if res < profit:
                res = profit

            if prices[right] < prices[left]:
                left = right
                right += 1
            else:
                right += 1
        
        return res
            

            
            
            

