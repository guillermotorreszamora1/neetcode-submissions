class Solution:

    def get_hours(self, piles: List[int], speed):
        hours = 0
        for pile in piles:
            n_bananas = pile
            hours += n_bananas//speed + (1 if n_bananas%speed else 0)
        return hours

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n_bananas = sum(piles)
        n_piles = len(piles)
        smallest_answer = int(n_bananas/h) + (1 if n_bananas%h else 0)
        biggest_answer = max(smallest_answer,max(piles))

        print(f"Smallest_answer:{smallest_answer}")
        print(f"Biggest_answer:{biggest_answer}")
        current_min = smallest_answer
        current_max = biggest_answer

        while (current_min < current_max):
            pivot = int((current_min + current_max)/2)
            n_hours = self.get_hours(piles, pivot)
            print(f"min:{current_min} max:{current_max} Speed:{pivot} hours:{n_hours}")
            if n_hours > h: #You need to eat faster
                current_min = pivot + 1
            else: #It fast enough but can we go slower
                if pivot == current_min:
                    return pivot
                current_max = pivot
        return current_min
