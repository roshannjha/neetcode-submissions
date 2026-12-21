class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy,sell = 0,1
        profit = [0]

        for i in range(len(prices)-1):
            profit.append(prices[sell] - prices[buy])
            if prices[buy] > prices[sell] :
                buy = sell
                sell +=1

            else:
                sell+=1

        return max(profit)

            




        