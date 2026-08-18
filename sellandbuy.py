class Solution:
    def maxProfit(self,prices):
        i,j = 0,1
        n = len(prices)
        stock=set()

        while i < n-1:
            if prices[j] > prices[i] and j < n:
                stock.add(prices[j]-prices[i])
                j +=1
            else:
                j +=1
            if j ==n:
                i +=1
                j =i+1
        if not stock:
            return 0
        else:
            return max(stock)  

        
          


prices = [7,1,5,3,6,4]
obj=Solution()
output= obj.maxProfit(prices)
print(output)                   
