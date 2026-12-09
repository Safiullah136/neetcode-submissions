class Solution:

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 1:
            return cost[0]

        if len(cost) == 2:
            return min(cost[0], cost[1])

        # if len(cost) == 3:
        #     return min(cost[1], cost[0]+cost[2])
        
        cost.append(0)
        a, b = cost[0], cost[1]
        for i in range(2, len(cost)):
            a, b = b, min(a + cost[i], b + cost[i])

        # c, d = cost[1], cost[2]
        # for i in range(3, len(cost)):
        #     c, d = d, min(c + cost[i], d + cost[i])

        return b