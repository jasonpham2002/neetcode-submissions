class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_trade = [0]
        min_price = [prices[0]]

        for i in prices:
            curr_trade = i - min_price[-1]
            if max_trade[-1] < curr_trade:
                max_trade.append(curr_trade)
            if min_price[-1] > i:
                min_price.append(i)
        return max_trade[-1]