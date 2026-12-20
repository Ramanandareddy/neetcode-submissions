class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cp=float('inf')
        p=float('-inf')
        for i in range(len(prices)):
            cp=min(prices[i],cp)
            p=max(p,prices[i]-cp)
        return p