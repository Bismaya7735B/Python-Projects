"""
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.
"""
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        price=min(prices)
        index=prices.index(price)
        profit=0
        if index==len(prices)-1:
             profit=0
        else:
            for i in range(index,len(prices)):
                v=(prices[i]-price)
                if v>profit:
                    profit=v
        return profit
sol=Solution()
class Solution1:
    def maxProfits(self,prices:list[int])-> int:
        minimum=prices[0]
        maxProfit=0
        for i in range(len(prices)):
            if minimum>prices[i]:
                minimum=prices[i]
            else:
                v=prices[i]-minimum
                if v>maxProfit:
                    maxProfit=v
        return maxProfit
sol1=Solution1()
if __name__=="__main__":
    # print(sol.maxProfit([7,1,5,3,6,4]))
    #print(sol1.maxProfits([7,1,5,3,6,4]))
    print(sol1.maxProfits([2,4,1]))
