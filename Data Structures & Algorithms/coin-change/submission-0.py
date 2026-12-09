class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = (amount+1) * [-1]

        dp[0] = 0
        # dp[1] = 1 if 1 in coins else -1

        for i in range(1, amount+1):
            for coin in coins:
                if coin <= i and dp[i - coin] != -1:
                    if dp[i] == -1:
                        dp[i] = 1 + dp[i - coin]
                    else:    
                        dp[i] = min(dp[i], 1 + dp[i - coin])

        return dp[amount]