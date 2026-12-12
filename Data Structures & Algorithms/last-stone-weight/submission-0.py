from heapq import heapify_max, heappop_max,heappush_max

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapify_max(stones)

        while len(stones) >= 2:
            y = heappop_max(stones)
            x = heappop_max(stones)

            if x < y:
                y = y - x
                heappush_max(stones, y)

        if len(stones):
            return stones[0]
        else:
            return 0
