class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #We use the sum of all cost +1 as inf
        max_cost = sum(cost)+ 1
        n_stairs = len(cost)
        cost.append(0)
        current_cost = [0 for i in range(0,len(cost))]

        current_cost[0]=cost[0]
        current_cost[1]=cost[1]
        for i in range(2,len(cost)):
            current_cost[i]=min(current_cost[i-1],current_cost[i-2])+cost[i]

        return current_cost[-1]

