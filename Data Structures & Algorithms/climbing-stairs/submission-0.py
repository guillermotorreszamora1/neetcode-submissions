class Solution:
    def climbStairs(self, n: int) -> int:
        number_of_ways = [0 for i in range(0,n+3)]
        number_of_ways[0] = 1
        for i in range(0,n):
            number_of_ways[i+1] += number_of_ways[i]
            number_of_ways[i+2] += number_of_ways[i]
        return number_of_ways[n]