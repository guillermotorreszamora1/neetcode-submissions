class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #We keep the current min and the current max
        #but we reset the max every time we find a new min
        maximum=prices[0]
        minimum=prices[0]
        profit=0
        for price in prices:
            if price < minimum:
                minimum,maximum=price,price
            if price > maximum:
                maximum=price
                if profit < (maximum-minimum):
                    profit=maximum-minimum
        return profit
        