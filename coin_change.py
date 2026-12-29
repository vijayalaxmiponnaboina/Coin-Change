class Solution:
    def rec(self,i,n,coins,amount,dp):
        if amount==0:
            return 0
        if i==n:
            return float('inf')
        if dp[i][amount]!=-1:
            return dp[i][amount]
        take=float('inf')
        if coins[i]<=amount:
            # take case
            take=1+self.rec(i,n,coins,amount-coins[i],dp)
        # not take case
        not_take=self.rec(i+1,n,coins,amount,dp)
        dp[i][amount]=min(take,not_take)
        return dp[i][amount]
    def coinChange(self, coins: list[int], amount: int) -> int:
        n=len(coins)
        dp=[[-1 for j in range(amount+1)] for i in range(n)]
        ans=self.rec(0,n,coins,amount,dp)
        return -1 if ans==float('inf') else ans